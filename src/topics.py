"""Seed topics for intermediate developers (about 2+ years of experience), 2026."""

SEED_TOPICS = [
    # --- Working With AI Coding Tools ---
    "Reviewing AI-generated code: the mistakes that look correct at first glance",
    "Context engineering: what a coding assistant needs to know to give a useful answer",
    "Writing a short spec before asking an AI to build a feature",
    "Using tests as guardrails when an AI agent changes your code",
    "Invented package names: how a suggested dependency can become a security hole",

    # --- Building Features With LLMs ---
    "Tokens and context windows: why a model forgets and why long prompts cost more",
    "Structured outputs: getting reliable JSON from a model and still validating it",
    "Tool calling: how a model asks your code to do something",
    "Embeddings and vector search: finding text by meaning instead of exact words",
    "Retrieval-augmented generation (RAG): answering from your own documents",
    "Fixed workflows vs. agents: when to let the model decide the next step",
    "Model Context Protocol (MCP): a standard way to connect models to tools and data",
    "Evals: how to test a feature whose output changes from run to run",
    "Controlling LLM cost and latency with caching, streaming, and model choice",

    # --- Security ---
    "Prompt injection: when data your model reads starts giving it orders",
    "Broken access control: checking who owns a record, not only who is logged in",
    "Sessions vs. JWTs: where login state lives and how you revoke it",
    "OAuth 2.0 and OpenID Connect: letting an app act for you vs. proving who you are",
    "Passkeys: signing in without a password",
    "XSS and CSRF: two browser attacks that developers often mix up",
    "Server-side request forgery (SSRF): when your server fetches an attacker's URL",
    "Secrets management: why a key in an environment variable is only the start",
    "Software supply chain safety: lockfiles, pinned versions, and dependency audits",

    # --- API Design and Communication ---
    "Offset vs. cursor pagination: why page 500 gets slow and rows get skipped",
    "Changing an API without breaking the clients that already use it",
    "Rate limiting with a token bucket",
    "Webhooks: verifying the sender and handling duplicate or late deliveries",
    "Polling, Server-Sent Events, and WebSockets: choosing how updates reach the client",
    "REST, GraphQL, and gRPC: what problem each one solves",
    "Timeouts and deadlines: why every network call needs a limit",
    "CORS: what the browser blocks, what it allows, and why",

    # --- Data in Production ---
    "Reading a query plan with EXPLAIN to find why a query is slow",
    "Composite indexes: why column order matters",
    "Connection pooling: why opening more database connections can make things worse",
    "Zero-downtime schema changes with the expand and contract pattern",
    "Read replicas and replication lag: why a user cannot see what they just saved",
    "Partitioning vs. sharding: splitting data inside one server or across many",
    "The transactional outbox: saving data and publishing an event without losing either",

    # --- Reliability and Distributed Systems ---
    "Message queues: at-least-once delivery and why consumers see duplicates",
    "Retries gone wrong: dead-letter queues and messages that always fail",
    "Circuit breakers: stopping one slow service from taking down the rest",
    "Backpressure: what to do when work arrives faster than you can finish it",
    "Eventual consistency explained through everyday product behavior",
    "The saga pattern: undoing a multi-step operation across services",
    "Latency percentiles: why the average hides your slowest users",
    "SLOs and error budgets: deciding how reliable is reliable enough",
    "Distributed tracing: following one request through many services",

    # --- Cloud, Containers, and Delivery ---
    "Container image layers: why your Docker build is slow and your image is large",
    "Liveness vs. readiness checks, and how the wrong one causes restart loops",
    "Memory and CPU limits: why a container gets killed or throttled",
    "Graceful shutdown: finishing current requests during a deployment",
    "Reverse proxies and load balancers: what sits in front of your app",
    "DNS and TTL: why a change does not reach everyone at once",
    "TLS certificates: what HTTPS actually proves",
    "Serverless cold starts and when serverless is a poor fit",
    "Infrastructure as code and configuration drift",
    "Feature flags: releasing code without releasing the feature",

    # --- Modern Python ---
    "Type hints are not runtime checks: validating data where it enters your program",
    "Structured concurrency with asyncio.TaskGroup",
    "Free-threaded Python: what changes for multithreaded code",

    # --- Engineering Judgment ---
    "Debugging by forming and testing hypotheses instead of guessing",
    "Using git bisect to find the commit that introduced a bug",
    "Reading an unfamiliar codebase: where to start and what to ignore",
    "Profiling before optimizing: finding the real bottleneck",
    "Architecture Decision Records: writing down why, not only what",
    "Replacing a legacy system gradually with the strangler fig pattern",
    "Blameless postmortems: learning from an outage without hunting for a culprit",
]
