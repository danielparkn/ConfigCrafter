"""Templates that ConfigCrafter mixes together."""

STACK_LIBRARY = {
    "web2": {
        "runtime": ["gunicorn", "node", "uwsgi"],
        "storage": ["postgres", "mysql", "sqlite"],
        "deployment": ["Docker", "Heroku", "DigitalOcean"],
        "observability": ["Datadog", "Sentry", "Prometheus"],
    },
    "web3": {
        "runtime": ["node", "rust", "python"],
        "storage": ["IPFS", "Gnosis Safe", "Filecoin"],
        "deployment": ["Lens", "Infura", "Chainstack"],
        "observability": ["Tenderly", "Blocknative", "Alchemy"],
    },
    "ai": {
        "runtime": ["python", "onnx", "cuda"],
        "storage": ["S3", "mlflow", "nebula"],
        "deployment": ["Lambda", "Kubernetes", "Batch"],
        "observability": ["Weights & Biases", "TensorBoard", "Grafana"],
    },
    "trading": {
        "runtime": ["rust", "python", "cpp"],
        "storage": ["kdb+", "postgres", "redis"],
        "deployment": ["Linux VPS", "AWS Fargate", "Bare metal"],
        "observability": ["Grafana", "Prometheus", "Datadog"],
    },
    "tooling": {
        "runtime": ["go", "node", "python"],
        "storage": ["bolt", "sqlite", "redis"],
        "deployment": ["GitHub Actions", "Terraform", "Docker"],
        "observability": ["Sentry", "LogDNA", "Honeycomb"],
    },
}
