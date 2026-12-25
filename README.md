<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Mohamed Mostafa, DevOps Engineer at Velents AI. Earth's night side seen from orbit, lit where the work is: Frankfurt, where the platform ran on AWS; a dashed arc carrying 100+ services to Azure in Sweden, home of the prod and test clusters; and Riyadh, the in-Kingdom deployment on Alibaba Cloud. White pips mark Cairo and Dubai.">
</picture>

I build and run the platforms products ship on. At **Velents AI** that means Kubernetes, ArgoCD GitOps and Terraform across Azure and Alibaba Cloud, the real-time voice stack under an AI calling product, and an in-Kingdom deployment for Saudi data residency.

I came to it through data engineering and still build there: lakehouses, streaming pipelines, batch ETL, and Coldbase Labs, the data engineering studio I founded for e-commerce brands.

Based in Cairo and Dubai. Open to UAE and remote roles.

<p>
<a href="https://mohamedmostafa-dev.vercel.app"><img src="assets/chip-portfolio.svg" height="40" alt="Portfolio"></a>
<a href="https://linkedin.com/in/mohamed-mostafam"><img src="assets/chip-linkedin.svg" height="40" alt="LinkedIn"></a>
<a href="mailto:engmohamedmostafa.m@gmail.com"><img src="assets/chip-email.svg" height="40" alt="Email"></a>
<a href="https://mohamedmostafa-dev.vercel.app/src/assets/resume/Mohamed-Mostafa-DevOps-Resume.pdf"><img src="assets/chip-resume-devops.svg" height="40" alt="DevOps résumé (PDF)"></a>
<a href="https://mohamedmostafa-dev.vercel.app/src/assets/resume/Mohamed-Mostafa-Data-Engineer-Resume.pdf"><img src="assets/chip-resume-data.svg" height="40" alt="Data engineering résumé (PDF)"></a>
</p>

## At Velents AI, since August 2026

1. **Month one.** Rightsizing cut monthly cloud spend 36%, from $33K to $21K, and OpenCost now tracks cost per workload.
2. **Migration.** I led 100+ services from AWS to Azure in Sweden, with minimal downtime.
3. **Riyadh.** The same Helm charts with per-cloud values became a reusable deployment stamp, and it stood up an in-Kingdom deployment on Alibaba Cloud.
4. **Today.** 3 Kubernetes clusters on 2 clouds, Azure prod and test plus Alibaba Cloud in Riyadh, all reconciled from one Git repo by ArgoCD.

Day to day I also run:

- **Voice:** real-time voice infrastructure on Kubernetes, with Asterisk, self-hosted LiveKit and TURN, SIP trunks and site-to-site IPsec VPNs.
- **Delivery:** CI/CD behind vulnerability-scan gates, OIDC promotions that check digest and provenance, Key Vault secrets, and Entra ID workload identity and SSO.
- **Observability:** the LGTM stack and ELK, with 129 alert rules and DR runbooks.

## What I work with

<picture>
  <source media="(max-width: 600px)" srcset="assets/paths-mobile.svg">
  <img src="assets/paths.svg" width="100%" alt="Two paths I work on. How a change reaches production: build with Jenkins and GitHub Actions, verify with image scans and provenance, deliver with ArgoCD and Helm, run on AKS and ACK with Terraform, observed end to end with the LGTM stack and ELK. The data path, end to end: ingest with Kafka and Debezium CDC, process with Spark and dbt, store in Iceberg and BigQuery, serve with Trino and ClickHouse, orchestrated with Airflow and observed with Prometheus, Grafana and ELK.">
</picture>

**Languages:** Python, SQL, Bash, Go, Java, C++, TypeScript<br>
**Cloud and platform:** Kubernetes, ArgoCD, Terraform, Helm, Azure, AWS, Alibaba Cloud, GCP, Docker, Jenkins, GitHub Actions, Linux<br>
**Data and streaming:** Spark, Kafka, Airflow, Iceberg, dbt, Flink, Debezium, Trino, ClickHouse, BigQuery<br>
**Storage, voice and observability:** PostgreSQL, Redis, Elasticsearch, Cassandra, MongoDB, MinIO, Grafana LGTM, Prometheus, ELK, LiveKit, Asterisk

## Systems I've built end to end

**[Modern Data Lakehouse Platform](https://github.com/mohamedmostafam0/Analytics-Data-Platform-with-a-Modern-Lakehouse-Architecture)**<br>
Bronze, Silver and Gold Iceberg tables built with Spark from Kafka and Debezium CDC, with ACID guarantees, schema evolution and time travel. Trino and Superset query the history, while a live path streams the CDC topic straight into ClickHouse.<br>
<sub>Spark, Iceberg, Kafka, Airflow, Trino, ClickHouse, MinIO</sub>

**[End-to-End Streaming Pipeline](https://github.com/mohamedmostafam0/End-to-end-DE-pipeline)**<br>
An Airflow DAG publishes records from a public API to Kafka, and Spark Structured Streaming applies an explicit schema and writes them into Cassandra. Kafka is the seam, so either side can stop, restart or scale on its own.<br>
<sub>Kafka, Spark, Airflow, Cassandra, Docker</sub>

**[Distributed Web Crawling System on GCP](https://github.com/mohamedmostafam0/Distributed-Web-Crawling-and-Indexing-System-GCP)**<br>
A master splits crawl jobs into Pub/Sub tasks, crawler VMs fetch pages into Cloud Storage, and indexers load them into Elasticsearch. Crawlers autoscale to 8 VMs, and Terraform provisions the stack with Cloud Monitoring alerts.<br>
<sub>GCP, Python, Terraform, Docker, Elasticsearch</sub>

**[Serverless Image Processing on AWS](https://github.com/mohamedmostafam0/Serverless-Image-Processing-with-S3-and-Lambda)**<br>
Browsers upload straight to S3 through pre-signed URLs, and an S3 event triggers a Lambda that resizes the image and records it in DynamoDB. All of it is defined in AWS CDK.<br>
<sub>AWS Lambda, S3, API Gateway, DynamoDB, CDK</sub>

**[Batch ETL for Retail Analytics](https://github.com/mohamedmostafam0/Retail-Analytics-ETL)**<br>
Airflow-orchestrated, Spark-processed batch ETL, with MinIO as S3-compatible staging so a run can be replayed without re-extracting, and BigQuery as the warehouse behind the dashboards.<br>
<sub>Airflow, Spark, MinIO, BigQuery, Docker</sub>

**[High-Performance DNS Server](https://github.com/mohamedmostafam0/DNS-server)**<br>
An RFC-compliant authoritative DNS server written from scratch in Python, with Redis caching: protocol work from first principles, deliberately outside the data stack.<br>
<sub>Python, Redis, Docker</sub>

## Certifications and education

- [AWS Certified Solutions Architect, Associate](https://www.credly.com/badges/3cb08b1f-d573-4841-8b09-df5e75cb2656/public_url), Jan 2026
- [Microsoft Certified: Fabric Data Engineer Associate (DP-700)](https://learn.microsoft.com/en-us/users/mohamedmostafa-3356/credentials/e61d62b93a798288), Oct 2026
- [Astronomer Certification: Apache Airflow 3](https://www.credly.com/badges/55846100-a491-47b6-93b7-6a4957c11963), Sep 2025
- [IBM Data Engineering Professional Certificate](https://www.coursera.org/account/accomplishments/professional-cert/95ZMP4FFU2EF) and [NoSQL, Big Data and Spark Foundations](https://www.coursera.org/account/accomplishments/specialization/KDGTU9PEH7AQ)
- [Google Cloud skill badges](https://www.cloudskillsboost.google/public_profiles/7d103d97-4e34-49fd-93fb-f7b7d06ae63e)
- Studying for AWS Certified Solutions Architect, Professional, target Feb 2027
- B.Eng. Computer Engineering and Software Systems, Ain Shams University and University of East London, dual degree, June 2026

---

Always happy to talk cloud platforms, data architecture, or a project you're trying to get off the ground. Write to [engmohamedmostafa.m@gmail.com](mailto:engmohamedmostafa.m@gmail.com).
