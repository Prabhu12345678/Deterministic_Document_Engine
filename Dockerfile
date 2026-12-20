FROM python:3.12-slim

WORKDIR /app

# Install git, graphviz, and readable TrueType fonts for offline diagram rendering
RUN apt-get update \
    && apt-get install -y --no-install-recommends git graphviz fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Pre-cache tree-sitter grammars in a world-readable path so any -u UID:GID can run 100% offline
ENV HOME=/tmp
ENV MPLCONFIGDIR=/tmp/matplotlib
ENV XDG_CACHE_HOME=/opt/cache
RUN mkdir -p /opt/cache \
    && python -c "import tree_sitter_language_pack as tslp; [tslp.get_language(l) for l in ['python','java','csharp','go','php','ruby','kotlin','scala','javascript','typescript','tsx','c','cpp','rust','sql','dockerfile','bash','powershell','hcl','yaml','json']]" \
    && chmod -R a+rX /opt/cache

COPY pyproject.toml ./
COPY tools ./tools

# Optional: build with --build-arg INSTALL_DOTNET=1 to enable live C# Roslyn analysis
# Placed BEFORE COPY doc_engine so Python code changes keep the .NET layer cached!
ARG INSTALL_DOTNET=0
ENV DOTNET_ROOT=/usr/local/dotnet
ENV PATH="${DOTNET_ROOT}:${PATH}"
RUN if [ "$INSTALL_DOTNET" = "1" ]; then \
        apt-get update && apt-get install -y --no-install-recommends curl ca-certificates libicu76 \
        && rm -rf /var/lib/apt/lists/* \
        && curl -fsSL https://dot.net/v1/dotnet-install.sh -o /tmp/dotnet-install.sh \
        && bash /tmp/dotnet-install.sh --channel 8.0 --install-dir /usr/local/dotnet \
        && rm -f /tmp/dotnet-install.sh \
        && dotnet restore /app/tools/roslyn-exporter/RoslynExporter.csproj; \
    fi

COPY doc_engine ./doc_engine
COPY llm_config.example.yaml ./

# Allow reading mounted git repos owned by host user
RUN git config --system --add safe.directory '*'

ENTRYPOINT ["python", "-m", "doc_engine.cli"]
CMD ["--help"]
