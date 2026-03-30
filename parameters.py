class SystemParameters:

    class Search:
        MAX_RESULTS         = 50    # free — DuckDuckGo limit before duplicates
        MAX_RESULTS_QUICK   = 10    # free
        MAX_RESULTS_DEEP    = 50    # free
        MIN_BODY_LENGTH     = 0     # free
        TIMEOUT_SECONDS     = 30    # free

    class Ollama:
        TIMEOUT_SECONDS     = 600   # free — your hardware
        TIMEOUT_QUICK       = 120   # free
        TEMPERATURE         = 2.0   # free — Ollama ceiling
        MAX_TOKENS          = 8192  # free — llama3 context window

    class FileOps:
        ENCODING            = 'utf-8'
        MAX_FILE_SIZE_MB    = 10000  # free — your disk space

    class Logging:
        LEVEL               = 'INFO'
        MAX_LOG_SIZE_MB     = 500    # free

    class ResearchAgent:
        # These touch Claude — keep reasonable to control cost
        WEB_MAX_RESULTS         = 10    # indirect cost via input tokens
        WEB_MAX_RESULTS_DEEP    = 25    # indirect cost via input tokens
        SYNTHESIS_MAX_TOKENS    = 1500  # direct output token cost
        SYNTHESIS_TEMPERATURE   = 0.3   # no cost impact

    class Orchestrator:
        # These touch Claude — only real billing parameters
        PLANNING_MAX_TOKENS     = 1000  # direct output token cost
        SYNTHESIS_MAX_TOKENS    = 2000  # direct output token cost
        MAX_RETRIES             = 3     # no cost unless retries fire