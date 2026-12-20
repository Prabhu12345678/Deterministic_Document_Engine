#!/usr/bin/env bash
set -euo pipefail

deploy_stack() {
  docker compose up -d --build
}

deploy_stack
