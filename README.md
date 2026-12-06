# Companies Using Amazon Web Services and Datadog Observability (2026 Sample)

Zero dependency MIT Python CLI and 50 row zero PII open sample extracted from the live SpecStream dataset (615 verified records as of December 2026). Every row includes a verifiable public source URL with zero personal emails or phone numbers.

Download the full 615 row CSV and Excel dataset on SpecStream:

* Full verified dataset: [https://specstream.ai/data/tech-stack-company-lists/companies-using-amazon-web-services-and-datadog](https://specstream.ai/data/tech-stack-company-lists/companies-using-amazon-web-services-and-datadog)
* Full vertical directory: [https://specstream.ai/data/tech-stack-company-lists](https://specstream.ai/data/tech-stack-company-lists)
* Ready CSV dataset catalog (2.515M+ buyable lists): [https://specstream.ai/data/lists](https://specstream.ai/data/lists)
* Live API and MCP documentation: [https://specstream.ai/docs/api](https://specstream.ai/docs/api)

## Usage

```bash
git clone https://github.com/Specstreamai/techstack-companies-using-datadog-cli.git
cd techstack-companies-using-datadog-cli
python3 cli.py --limit 10
python3 cli.py --search "a" --json
python3 cli.py --live
```

## Schema

| Column | Description |
|---|---|
| `Company Name` | Verified field from the live SpecStream tech stack company lists dataset |
| `Domain` | Verified field from the live SpecStream tech stack company lists dataset |
| `Authority Score` | Verified field from the live SpecStream tech stack company lists dataset |
| `Referring Domains` | Verified field from the live SpecStream tech stack company lists dataset |
| `Vendor Used` | Verified field from the live SpecStream tech stack company lists dataset |
| `Vendor Stack Count` | Verified field from the live SpecStream tech stack company lists dataset |
| `AI Vendors Used` | Verified field from the live SpecStream tech stack company lists dataset |
| `Source` | Verified field from the live SpecStream tech stack company lists dataset |

## Coverage

* Sample rows included: 50
* Total verified rows in full dataset: 615
* Sample license: MIT (code) and CC BY 4.0 (sample data, attribution to SpecStream at https://specstream.ai/data/tech-stack-company-lists)
