using OnAirNative.Models;
using OnAirNative.Services;

namespace OnAirNative.Tests.Services;

/// <summary>
/// Covers TranscriptionRouting — the static checks that decide whether a cloud/local-server
/// transcription request can actually be made, and therefore whether WhisperService should
/// fall back to the loaded in-process ggml model.
/// </summary>
public class WhisperServiceTests
{
    private static AppConfig MakeConfig(string transcriptionProvider) => new()
    {
        TranscriptionProvider = transcriptionProvider,
        Azure  = new AzureConfig  { Endpoint = "https://x.openai.azure.com", Key = "k", WhisperDeployment = "whisper" },
        OpenAi = new OpenAiConfig { Key = "k" },
        Groq   = new GroqConfig   { Key = "k" },
        Local  = new LocalConfig  { BaseUrl = "http://localhost:11434/v1", WhisperModel = "whisper-large-v3" },
    };

    [Theory]
    [InlineData("azure")]
    [InlineData("openai")]
    [InlineData("groq")]
    [InlineData("local")]
    public void IsApiTranscriptionConfigured_FullyConfigured_ReturnsTrue(string provider)
    {
        Assert.True(TranscriptionRouting.IsApiTranscriptionConfigured(MakeConfig(provider)));
    }

    [Fact]
    public void IsApiTranscriptionConfigured_GroqMissingKey_ReturnsFalse()
    {
        var cfg = MakeConfig("groq");
        cfg.Groq.Key = "";
        Assert.False(TranscriptionRouting.IsApiTranscriptionConfigured(cfg));
    }

    [Fact]
    public void IsApiTranscriptionConfigured_LocalMissingWhisperModel_ReturnsFalse()
    {
        var cfg = MakeConfig("local");
        cfg.Local.WhisperModel = "";
        Assert.False(TranscriptionRouting.IsApiTranscriptionConfigured(cfg));
    }

    [Fact]
    public void IsApiTranscriptionConfigured_AzureMissingDeployment_ReturnsFalse()
    {
        var cfg = MakeConfig("azure");
        cfg.Azure.WhisperDeployment = "";
        Assert.False(TranscriptionRouting.IsApiTranscriptionConfigured(cfg));
    }
}
