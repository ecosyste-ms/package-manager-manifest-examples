# docker - Container Platform

## Overview

Docker is a platform for developing, shipping, and running applications in containers. While not a traditional package manager, Dockerfiles serve as manifest files that define container images and their dependencies.

**PURL Type:** `docker`

**Registry:** https://hub.docker.com/

## File Types

### Manifest Files

- **Dockerfile** - Container image definition
  - Instructions to build an image
  - Base image specification
  - Package installations
  - File operations
  - Environment configuration
  - Entrypoint/command

- **docker-compose.yml** - Multi-container application
  - YAML format
  - Service definitions
  - Networks and volumes
  - Dependencies between services

### Image References

Images are referenced by:
- `name:tag` - e.g., `python:3.10`
- `registry/name:tag` - e.g., `ghcr.io/user/app:latest`
- Digest: `name@sha256:abc123...`

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `Dockerfile` | Dockerfile | Created | Basic Python application image |
| `Dockerfile-multistage` | Dockerfile | Created | Multi-stage build for Node.js app |

## Container Platform

### Docker

- Container platform (2013+)
- Image-based deployment
- Layered filesystem
- Registry distribution

**Manifest:** `Dockerfile`
- Domain-specific language
- Instructions for building images
- FROM, RUN, COPY, CMD, etc.

**Image ID/Digest:** Cryptographic hash of image
- Used for exact image specification
- Immutable reference

**Links:**
- Source Code: https://github.com/moby/moby
- Documentation: https://docs.docker.com/
- Dockerfile Reference: https://docs.docker.com/engine/reference/builder/
- Docker Hub: https://hub.docker.com/

## Key Features

### Basic Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "app.py"]
```

### Multi-Stage Builds

```dockerfile
# Build stage
FROM node:18 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage
FROM node:18-slim
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY package*.json ./
RUN npm ci --only=production
EXPOSE 3000
CMD ["node", "dist/index.js"]
```

### Common Instructions

**FROM** - Base image:
```dockerfile
FROM ubuntu:22.04
FROM python:3.10-alpine
FROM scratch  # Empty base
```

**RUN** - Execute commands:
```dockerfile
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*
```

**COPY/ADD** - Copy files:
```dockerfile
COPY requirements.txt /app/
ADD https://example.com/file.tar.gz /tmp/
```

**WORKDIR** - Set working directory:
```dockerfile
WORKDIR /app
```

**ENV** - Set environment variables:
```dockerfile
ENV NODE_ENV=production \
    PORT=3000
```

**EXPOSE** - Document ports:
```dockerfile
EXPOSE 8080
EXPOSE 443
```

**CMD** - Default command:
```dockerfile
CMD ["python", "app.py"]
CMD python app.py  # Shell form
```

**ENTRYPOINT** - Fixed command:
```dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]  # Default args
```

**ARG** - Build arguments:
```dockerfile
ARG VERSION=latest
FROM python:${VERSION}
```

**LABEL** - Metadata:
```dockerfile
LABEL maintainer="user@example.com" \
      version="1.0" \
      description="My app"
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://db:5432/app
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app

  db:
    image: postgres:15
    environment:
      POSTGRES_DB: app
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine

volumes:
  pgdata:
```

### Best Practices

**Layer caching:**
```dockerfile
# Copy dependencies first (changes less often)
COPY package.json package-lock.json ./
RUN npm ci

# Copy source code after (changes more often)
COPY . .
```

**Minimize layers:**
```dockerfile
# Bad - many layers
RUN apt-get update
RUN apt-get install -y git
RUN apt-get install -y curl

# Good - single layer
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*
```

**Use .dockerignore:**
```
node_modules
.git
*.md
.env
```

**Non-root user:**
```dockerfile
RUN adduser --disabled-password --gecos '' appuser
USER appuser
```

### Image Tags

```bash
# Build with tag
docker build -t myapp:1.0 .

# Multiple tags
docker build -t myapp:1.0 -t myapp:latest .

# Registry prefix
docker build -t ghcr.io/user/myapp:1.0 .
```

### Health Checks

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:8000/health || exit 1
```

## Common Commands

**Building:**
- `docker build -t name:tag .` - Build image
- `docker build --no-cache -t name:tag .` - Build without cache

**Running:**
- `docker run name:tag` - Run container
- `docker run -d -p 8000:8000 name:tag` - Run detached with port mapping
- `docker run -it name:tag /bin/bash` - Interactive shell

**Images:**
- `docker images` - List images
- `docker pull name:tag` - Pull image
- `docker push name:tag` - Push image
- `docker rmi name:tag` - Remove image

**Compose:**
- `docker-compose up` - Start services
- `docker-compose up -d` - Start in background
- `docker-compose down` - Stop and remove
- `docker-compose logs` - View logs

## Additional Resources

- [Dockerfile Reference](https://docs.docker.com/engine/reference/builder/)
- [Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Multi-stage Builds](https://docs.docker.com/build/building/multi-stage/)
