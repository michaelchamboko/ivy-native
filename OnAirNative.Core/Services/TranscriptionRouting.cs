using OnAirNative.Models;

namespace OnAirNative.Services;

/// <summary>
/// Static routing checks for transcription — which provider key actually handles a request,
/// and whether that path has enough settings to make one. Lives in Core (not the WinUI app's
/// WhisperService) so unit tests can verify the decision table without dragging in WinAppSDK.
/// </summary>
public static class TranscriptionRouting
{
    /// <summary>Resolves which provider key actually handles cloud transcription — always
    /// <see cref="AppConfig.TranscriptionProvider"/>, i.e. whatever the Transcription dropdown
    /// shows, full stop.</summary>
    public static string ResolveProvider(AppConfig cfg) => cfg.TranscriptionProvider;

    /// <summary>Whether the configured API transcription path has enough settings to actually
    /// make a request (key + endpoint/deployment for Azure, key for OpenAI/Groq, WhisperModel
    /// for the self-hosted Local LM). Used to decide whether to fall back to the in-process
    /// local model when it's loaded.</summary>
    public static bool IsApiTranscriptionConfigured(AppConfig cfg) =>
        ResolveProvider(cfg) switch
        {
            "azure" => !string.IsNullOrEmpty(cfg.Azure.Endpoint)
                    && !string.IsNullOrEmpty(cfg.Azure.Key)
                    && !string.IsNullOrEmpty(cfg.Azure.WhisperDeployment),
            "local" => !string.IsNullOrEmpty(cfg.Local.WhisperModel),
            "groq"  => !string.IsNullOrEmpty(cfg.Groq.Key),
            _       => !string.IsNullOrEmpty(cfg.OpenAi.Key), // "openai" and anything else
        };
}
