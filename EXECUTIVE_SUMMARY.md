# CotizaSpec — Executive Summary

## Overview

CotizaSpec is a web application that applies Spec-Driven Development to business quote generation for small and medium enterprises (MyPES) in Bolivia. The system allows a business owner to define their product catalog, prices, and commercial policies once in a structured Markdown specification file. From that point on, any vendor can generate validated, branded PDF quotes from natural-language customer requests.

## Problem Statement

Small businesses in Santa Cruz, Bolivia face a recurring operational problem: inconsistent quoting. Different vendors apply different prices, unauthorized discounts, and delivery dates that the business cannot honor. Correcting these errors after the fact damages client relationships and reduces margins.

## Solution Architecture

CotizaSpec implements the five-layer SDD model:

| Layer | Implementation |
|---|---|
| Specification | `business-spec.md` — owner-maintained Markdown file with catalog, prices, policies |
| Generation | LLM adapter (GPT-4o-mini / Ollama fallback) maps natural-language requests to catalog items |
| Artifacts | PDF quote, proforma invoice, contract draft — all regenerable and disposable |
| Validation | Deterministic Python rule engine — checks catalog existence, exact prices, discount limits, delivery feasibility |
| Runtime | FastAPI backend + Next.js frontend |

## Key Design Decisions

- **Spec as single source of truth**: No vendor input can override a price or discount defined in the spec.
- **Deterministic validation gate**: LLM hallucinations are caught before any document reaches the client.
- **PII isolation**: Fiscal data (NIT, banking) is never sent to the external LLM provider.
- **Offline fallback**: Ollama local instance ensures the system works without internet connectivity.

## Target Audience

Non-IT business owners and their sales teams. The system requires no programming knowledge. A business owner can configure their spec in under 10 minutes; a vendor can generate a validated quote in under 30 seconds.

## MVP Scope

- Single business spec per instance
- Natural-language quote generation in Spanish
- Deterministic validation with specific error messages
- PDF output (quote + optional proforma)
- Quote history with status tracking
- Offline capability via Ollama

## SDD Compliance

This case study directly implements the SDD pattern: the specification drives all downstream artifacts, and no artifact can be generated that violates the specification. The validation layer enforces this programmatically, not through convention.

## Repository

`cotiza-spec/` — all source code, specifications, templates, and documentation are contained in this folder.
