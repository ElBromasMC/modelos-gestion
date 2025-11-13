FROM docker.io/python:3.13-alpine AS base

# Install run-time and compile-time system dependencies
USER root
RUN apk add --no-cache \
    make \
    nodejs \
    npm

# Create and switch to non-root user
RUN addgroup -g 1000 runner \
    && adduser -G runner -u 1000 -D runner
USER runner

# Install run-time and compile-time local dependencies

# Create required folders and change to source directory
RUN mkdir /home/runner/src
WORKDIR /home/runner/src

# Install run-time and compile-time project dependencies
#COPY --chown=runner:runner package.json package-lock.json ./
#RUN npm install

#
# Production
#

FROM base AS production

# Copy source and build
USER runner
WORKDIR /home/runner/src
COPY --chown=runner:runner . .

# Create required folders
RUN mkdir -p /home/runner/src/uploads

# Expose required ports
EXPOSE 8080

# Define entrypoint
COPY --chown=runner:runner ./scripts/entrypoint-prod.sh /home/runner/
ENTRYPOINT ["/home/runner/entrypoint-prod.sh"]

#
# Development
#

FROM base AS development

# Install dev-time system dependencies
USER root
RUN apk add --no-cache \
    inotify-tools \
    bash \
    ripgrep

# Fix npm -g installation
RUN install -d -m 0775 -o runner -g runner /usr/local/lib/node_modules \
    && chown -R runner:runner /usr/local/bin

# Change to non-root user
USER runner

# Install dev-time local dependencies
RUN npm install -g @anthropic-ai/claude-code

# Change to source directory
WORKDIR /home/runner/src

# Install dev-time project dependencies
#RUN npm install

# Move temporally project dependencies and clean source directory
#RUN mv node_modules ../ \
#    && find /home/runner/src -mindepth 1 -delete

# Expose required ports
EXPOSE 8080

# Define entrypoint
COPY --chown=runner:runner ./scripts/entrypoint-dev.sh /home/runner/
ENTRYPOINT ["/home/runner/entrypoint-dev.sh"]

