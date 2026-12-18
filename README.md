# mailgate-preflight-examples

Minimal examples for the **MailGate Preflight API**: live email deliverability checks (MX, SPF including the RFC 7208 10-DNS-lookup limit, DMARC policy, CAA) returned as JSON with a 0-100 score, grade and DNS fix strings.

- Live tool + free demo: https://rev-engine-c001.escalatorbrief.workers.dev/
- Docs: https://rev-engine-c001.escalatorbrief.workers.dev/docs
- OpenAPI 3.1: https://rev-engine-c001.escalatorbrief.workers.dev/openapi.json
- llms.txt: https://rev-engine-c001.escalatorbrief.workers.dev/llms.txt

## Pricing
- Free demo: POST /api/demo, 3 checks per IP per UTC day.
- Paid: $19 one-time for 1,000 API credits via Stripe Checkout: https://buy.stripe.com/28E00kftxdoTc3V5AKd7q07

## Quick start

    # Free demo (no key)
    curl -X POST https://rev-engine-c001.escalatorbrief.workers.dev/api/demo \
      -H "Content-Type: application/json" -d '{"domain":"example.com"}'

    # Paid endpoint
    curl -X POST https://rev-engine-c001.escalatorbrief.workers.dev/api/deliver \
      -H "Authorization: Bearer $MAILGATE_API_KEY" \
      -H "Content-Type: application/json" -d '{"domain":"example.com"}'

See check.mjs (Node 18+) and check.py (Python 3, standard library only).

## License
MIT
