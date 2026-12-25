<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Mohamed Mostafa, DevOps Engineer at Velents AI. A map of Earth at night. The platform used to run on AWS in Frankfurt, and a dashed line labelled 100+ services goes from there to Azure in Sweden, where the prod and test clusters are. Riyadh is labelled Alibaba Cloud, in-Kingdom deployment. White dots mark Cairo and Dubai.">
</picture>
</p>

I'm a DevOps engineer at Velents AI. I run our Kubernetes clusters on Azure and Alibaba Cloud with ArgoCD and Terraform. The work includes the real-time voice stack behind our AI calling product and a deployment in Riyadh for Saudi data residency.

I started out in data engineering and still build lakehouses and streaming pipelines. I also founded Coldbase Labs, a data engineering studio for e-commerce brands.

Cairo and Dubai. Open to roles in the UAE, Egypt or remote.

<p>
<a href="https://mohamedmostafa-dev.vercel.app"><img src="assets/chip-portfolio.svg" height="40" alt="Portfolio"></a>
<a href="https://linkedin.com/in/mohamed-mostafam"><img src="assets/chip-linkedin.svg" height="40" alt="LinkedIn"></a>
<a href="mailto:engmohamedmostafa.m@gmail.com"><img src="assets/chip-email.svg" height="40" alt="Email"></a>
<a href="https://mohamedmostafa-dev.vercel.app/src/assets/resume/Mohamed-Mostafa-DevOps-Resume.pdf"><img src="assets/chip-resume-devops.svg" height="40" alt="DevOps résumé (PDF)"></a>
<a href="https://mohamedmostafa-dev.vercel.app/src/assets/resume/Mohamed-Mostafa-Data-Engineer-Resume.pdf"><img src="assets/chip-resume-data.svg" height="40" alt="Data engineering résumé (PDF)"></a>
</p>

## At Velents AI, since August 2026

I led the move of 100+ services from AWS to Azure with minimal downtime, and reused the same Helm charts, with per-cloud values, for an in-Kingdom deployment on Alibaba Cloud in Riyadh. The Azure prod and test clusters and the Riyadh cluster all deploy from one Git repo with ArgoCD. Cloud spend went from $33K to $15K a month (55% less).

I also took on the voice stack, delivery, monitoring and the DR runbooks. The voice stack runs Asterisk, self-hosted LiveKit and TURN on Kubernetes, with SIP trunks and site-to-site IPsec VPNs. Images pass a scan gate before they ship, OIDC promotions check their digest and provenance, secrets are in Key Vault, and workloads use Entra ID workload identity. Monitoring is LGTM and ELK with 129 alert rules, and OpenCost shows cost per workload.

## What I work with

Languages: Python, SQL, Bash, Go, Java, C++, TypeScript<br>
Cloud and platform: Kubernetes, ArgoCD, Terraform, Helm, Azure, AWS, Alibaba Cloud, GCP, Docker, Jenkins, GitHub Actions, Linux<br>
Data and streaming: Spark, Kafka, Airflow, Iceberg, dbt, Flink, Debezium, Trino, ClickHouse, BigQuery<br>
Storage: PostgreSQL, Redis, Elasticsearch, Cassandra, MongoDB, MinIO<br>
Observability: Grafana LGTM, Prometheus, ELK<br>
Voice: LiveKit, Asterisk

## Projects

[Data lakehouse](https://github.com/mohamedmostafam0/Analytics-Data-Platform-with-a-Modern-Lakehouse-Architecture)<br>
Spark builds Bronze, Silver and Gold Iceberg tables from Kafka and Debezium CDC for Trino and Superset, while a live path streams the same CDC topic into ClickHouse.

[Streaming pipeline](https://github.com/mohamedmostafam0/End-to-end-DE-pipeline)<br>
Airflow publishes records from a public API to Kafka, and Spark Structured Streaming writes them into Cassandra against an explicit schema.

[Distributed web crawler on GCP](https://github.com/mohamedmostafam0/Distributed-Web-Crawling-and-Indexing-System-GCP)<br>
Pub/Sub hands crawl tasks to up to 8 autoscaling crawler VMs, and indexers load the pages into Elasticsearch, all provisioned with Terraform.

[Serverless image processing on AWS](https://github.com/mohamedmostafam0/Serverless-Image-Processing-with-S3-and-Lambda)<br>
Pre-signed S3 uploads trigger a Lambda that resizes each image and records it in DynamoDB. The whole stack is written in AWS CDK.

[Retail analytics ETL](https://github.com/mohamedmostafam0/Retail-Analytics-ETL)<br>
Airflow and Spark stage data in MinIO, so a run can be replayed without re-extracting, then load it into BigQuery for the dashboards.

[DNS server](https://github.com/mohamedmostafam0/DNS-server)<br>
An RFC-compliant authoritative DNS server written from scratch in Python, with Redis caching.

## Certifications and education

- [AWS Certified Solutions Architect, Associate](https://www.credly.com/badges/3cb08b1f-d573-4841-8b09-df5e75cb2656/public_url), Jan 2026
- [Microsoft Certified: Fabric Data Engineer Associate (DP-700)](https://learn.microsoft.com/en-us/users/mohamedmostafa-3356/credentials/e61d62b93a798288), Oct 2026
- [Astronomer Certification: Apache Airflow 3](https://www.credly.com/badges/55846100-a491-47b6-93b7-6a4957c11963), Sep 2025
- [IBM Data Engineering Professional Certificate](https://www.coursera.org/account/accomplishments/professional-cert/95ZMP4FFU2EF) and [NoSQL, Big Data and Spark Foundations](https://www.coursera.org/account/accomplishments/specialization/KDGTU9PEH7AQ)
- [Google Cloud skill badges](https://www.cloudskillsboost.google/public_profiles/7d103d97-4e34-49fd-93fb-f7b7d06ae63e)
- Studying for AWS Certified Solutions Architect, Professional, target Feb 2027
- B.Eng. Computer Engineering and Software Systems, Ain Shams University and University of East London, dual degree, June 2026

---

Email: [engmohamedmostafa.m@gmail.com](mailto:engmohamedmostafa.m@gmail.com)
