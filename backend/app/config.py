from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}

    # Elasticsearch Serverless
    elasticsearch_url: str = "http://localhost:9200"
    elasticsearch_api_key: str = ""

    # Content index + semantic search (flip to v2 + true after EIS reindex cutover)
    content_items_index: str = "aitube-content-items"
    enable_semantic_search: bool = False
    semantic_inference_id: str = ".jina-embeddings-v5-omni-nano"
    content_items_index_v2: str = "aitube-content-items-v2"

    # Anthropic
    anthropic_api_key: str = ""

    # Hermes summarization offload via `hermes -z` over SSH. Disabled by default;
    # when off, summaries use Claude Haiku exactly as before.
    hermes_enabled: bool = False
    hermes_ssh_target: str = "hermes"      # ssh destination: ~/.ssh/config alias, or user@host
    hermes_ssh_opts: str = ""              # extra ssh args, e.g. "-i /run/secrets/hermes_key -p 22"
    hermes_model: str = "gpt-5.5"          # `-m` model for summaries; "" = Hermes profile default
    hermes_profile: str = "aitube"         # `-p` dedicated neutral profile (no "Rex" persona)
    hermes_timeout_seconds: int = 120

    # Summarizer evaluation (Haiku vs Hermes). Off in normal operation.
    summary_eval_index: str = "aitube-summary-evals"
    # Shadow eval: fraction of live summaries (0.0-1.0) for which we ALSO run the other
    # engine and store the pair for comparison. 0 = off (no extra calls/cost).
    summary_eval_shadow_rate: float = 0.0

    # Server
    host: str = "0.0.0.0"
    port: int = 8000

    # Content-DLP
    content_dlp_url: str = "http://localhost:7055"

    # Elastic APM (Observability)
    elastic_apm_server_url: str = ""
    elastic_apm_secret_token: str = ""
    elastic_apm_api_key: str = ""
    elastic_apm_environment: str = "development"

    # Polling
    youtube_max_age_days: int = 5
    podcast_max_age_days: int = 5
    rss_max_age_days: int = 90

    # Content categorization (content_classifier.py). "eis" = Jina Decision v1 on Elastic's
    # managed _inference endpoint, with Jev as the per-call fallback; "jev" = Jev only.
    category_engine: str = "eis"
    category_eis_inference_id: str = ".jina-decision-v1_decision"

    # Jev, OpenRouter's decisions model (categorization fallback, and the experiment baseline)
    openrouter_api_key: str = ""
    jev_model: str = "~typesafe/jev-latest"
    jev_timeout_seconds: int = 15

    # Candidate categorizer for the offline Jev-vs-candidate experiment
    # (services/category_eval.py, scripts/eval_categorizers.py). Never used by the
    # ingest path. api: "chat" (OpenAI-compatible base URL, e.g. http://fiddynix:8000/v1)
    # or "decisions" (Jev-style endpoint, full URL).
    candidate_classifier_api: str = "chat"
    candidate_classifier_url: str = ""
    candidate_classifier_model: str = ""
    candidate_classifier_api_key: str = ""
    candidate_classifier_timeout_seconds: int = 60

    # Topic-flow clustering (Jina task=clustering embeddings)
    jina_api_key: str = ""
    jina_embeddings_url: str = "https://api.jina.ai/v1/embeddings"
    # v5 with task="clustering" matches the blog post; v3 would use task="separation".
    jina_clustering_model: str = "jina-embeddings-v5-omni-nano"
    jina_clustering_task: str = "clustering"
    jina_clustering_dims: int = 768
    cluster_lookback_days: int = 30
    cluster_similarity_threshold: float = 0.62
    cluster_seed_separation: float = 0.55
    cluster_min_size: int = 3
    cluster_density_sample_pct: float = 0.05
    cluster_max_seeds: int = 40
    umap_neighbors: int = 15
    umap_min_dist: float = 0.1


settings = Settings()
