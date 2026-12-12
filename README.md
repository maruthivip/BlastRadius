# Tidewater Freight estate

Monorepo for Tidewater's freight-forwarding platform: pricing, booking, billing,
tracking and notifications for ocean and rail consignments.

| Path | What it is |
| --- | --- |
| `libs/tidekit` | Core SDK: money, ids, Kafka event envelopes, config helpers |
| `libs/tidekit_geo` | Port coordinates, pricing zones and distances (built on tidekit) |
| `services/rates_svc` | Lane rate cards and the diesel fuel index |
| `services/quote_svc` | Prices shipments and stores quotes |
| `services/booking_svc` | Confirms bookings from accepted quotes |
| `services/billing_svc` | Issues invoices for confirmed bookings |
| `services/tracking_svc` | Opens shipments and records scan events |
| `services/notify_svc` | E-mails customers when invoices are issued |
| `jobs/reconciler` | Nightly booking vs invoice reconciliation |
| `jobs/reporting` | Scheduled finance reports |
| `tools/loadgen` | Staging load generator |
| `infra` | Local docker-compose and Kafka topic definitions |

Quote totals include a fuel surcharge and remote-area fees; see `apply_surcharges`
in the pricing module. Scan events are produced by the HarborScan handheld app,
which is maintained in a separate repository.

## Running tests

```bash
pip install -r requirements-dev.txt
pytest
```
