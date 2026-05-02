# Roadmap

## FR / NFR Coverage

### Functional Requirements

| Requirement | Status | Notes |
|-------------|--------|-------|
| Support The One API | ✅ | 5 endpoints across movies and quotes |
| No default API key | ✅ | `api_key` required, validated at construction |
| SDK abstractions need not mirror API 1-1 | ✅ | `Movies`/`Quotes` resource classes abstract the flat API |
| SDK and API version as independent entities; docs state supported version | ✅ | Supports The One API v2, stated in README |

### Non-Functional Requirements

| Requirement | Status | Notes |
|-------------|--------|-------|
| **Reliability** — retries, backoff, jitter, timeouts, configurable with defaults | ✅ | Fully implemented in `Transport` |
| **Consistency** — predictable interfaces, conventions, errors | ✅ | Uniform method signatures, typed error hierarchy |
| **Usability** — simplicity of usage | ✅ | Clean `client.movies.list()` interface |
| **Usability** — self-documenting methods | ✅ | Docstrings with args and examples throughout |
| **Usability** — explicit documentation kept up-to-date | ✅ | README covers all features |
| **Usability** — deprecation warnings | ❌ | No mechanism exists |
| **Usability** — no breaking changes without deprecation | ❌ | No mechanism exists |
| **Usability** — communicates synchronous/blocking | ✅ | Stated in README |
| **Performance** — no patterns beyond what the API supports | ✅ | No background fetching, no auto-pagination |
| **Performance** — no unnecessary API calls | ✅ | Pagination is explicit and consumer-driven |
| **Security** — no logging of credentials or sensitive data | ✅ | No logging implemented; no risk of credential leakage |
| **Security** — TLS by default | ✅ | `requests` enforces HTTPS; base URL is HTTPS |
| **Observability** — errors not silently consumed | ✅ | Only retries are silent; all final errors raised as typed exceptions |
| **Observability** — consumer can inspect/log SDK behavior | ❌ | `log_level` config exists but logging is not implemented |
| **Observability** — telemetry only when opted in | ⚠️ | `telemetry` flag exists in config but does nothing |
| **Configurability** — global config for consumer access patterns | ✅ | `ClientConfig` with all relevant knobs |
| **Configurability** — per-method config overrides | ❌ | Not implemented |
| **Quality** — unit and integration tests | ⚠️ | 98% unit test coverage. No integration tests |

---

## Launch-critical gaps

### Implement logging via `log_level` config
- **NFR (Observability):** SDK shall provide consumers with ways to inspect and log underlying behaviors.
- `log_level` is a public `ClientConfig` field but is wired to nothing. Consumers who set it will expect output.

### Implement or remove `telemetry` config
- **NFR (Observability):** Telemetry metrics shall be emitted only when explicitly opted in.
- `telemetry=True` silently does nothing. Either implement it or remove the field before launch to avoid misleading consumers.

### Integration tests
- **NFR (Quality):** All SDK behaviors and methods shall be thoroughly covered by unit and integration tests.
- Unit test coverage is at 98%. No integration tests exist. Integration tests catch API contract drift that mocks cannot.

---

## Nice-to-have

### Deprecation mechanism
- **NFR (Usability):** SDK shall warn consumers when functionality is planned for deprecation.
- Not relevant at v1.0 with no prior version to deprecate. Needed before any breaking change is shipped.

### Per-method configuration overrides
- **NFR (Configurability):** Beyond global Client configuration, the SDK shall provide per-method overrides.
- Global `ClientConfig` covers the common case. Per-method overrides (e.g. custom timeout on a single call) add flexibility for advanced consumers.

### Lazy pagination / iterator
- **TODO in client.py**
- Current `ListResponse` with `page`/`pages`/`total` is functional. An iterator that fetches pages on demand would be a nicer ergonomic for consumers processing large result sets.
