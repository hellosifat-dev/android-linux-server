# Worker architecture

The proposed Debian 13 amd64 host runs the API, queue and fallback consumer in Docker Compose. Phones initiate outbound HTTPS requests. CPU time and storage can be shared through jobs. Memory stays local to each machine.

1. Store the input checksum, job ID, resource budget and task type durably. Enqueue the ID in a private [Redis Stream](https://redis.io/docs/latest/develop/data-types/streams/).
2. Authenticate a worker with a revocable scoped credential. Lease one compatible job with a deadline and attempt number.
3. Accept only predefined operations on bounded inputs. The ARM64 worker processes local scratch files and returns a checksummed result.
4. Reject stale attempts. Commit once per job ID before acknowledging the queue entry. Reclaim expired leases, cap retries and quarantine persistent errors.
5. Monitor heartbeat age, retries, latency, disk space and thermal warnings. Route work to Debian when the phone disappears.

Keep databases, secrets, public ingress and sustained CPU loads on Debian. Try parsing, hashing and small transformations on Android. Rebuild native dependencies for each ABI and C library. Keep Docker and K3s off the unprivileged phone. A multi-platform image alone cannot provide container privileges.
