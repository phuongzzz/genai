FROM python:3.10-slim

# Cài các thư viện hệ thống cần thiết để build spaCy
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    zsh \
    && rm -rf /var/lib/apt/lists/*

# Cài Python libraries
RUN pip install --no-cache-dir \
    numpy==1.26.1 \
    pandas \
    scikit-learn \
    matplotlib \
    seaborn \
    jupyter \
    nltk \
    spacy==3.6.0 \
    transformers \
    torch \
    sentencepiece \
    datasets \
    opencv-python \
    opencv-contrib-python

WORKDIR /workspace
EXPOSE 8888

CMD ["/usr/bin/zsh"]
