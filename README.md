<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-static.svg">
  <img src="assets/banner.svg" width="100%" alt="Software Development → Cloud & DevOps → Cybersecurity → Data Engineering">
</picture>

## Reno Reji Matthew

**Cloud & DevOps engineer in training, with a security-first habit.**
MCA (final year) at CHRIST University, Bengaluru · graduating 2027 · open to DevOps, cloud and security internships.

I like building small applications and then doing the harder part properly: tests, CI/CD,
infrastructure as code, monitoring, and security checks around them. Most of my recent work
is a URL shortener deployed on AWS, a network vulnerability scanner, and an ML-based
detection-and-response research prototype.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-reno--reji--matthew-77B7FF?style=flat-square&labelColor=0E1C33)](https://linkedin.com/in/reno-reji-matthew)
[![Email](https://img.shields.io/badge/Email-renorejimatthew07%40gmail.com-77B7FF?style=flat-square&labelColor=0E1C33)](mailto:renorejimatthew07@gmail.com)
[![snipr](https://img.shields.io/badge/Flagship-snipr-77B7FF?style=flat-square&labelColor=0E1C33)](https://github.com/Reno07Matthew/snipr)

---

### How I ship

<img src="assets/pipeline.svg" width="100%" alt="Delivery loop: code and test, security scan, build, provision, deploy, observe, recover, practise failure, then back to code.">

<sub>The delivery loop behind <a href="https://github.com/Reno07Matthew/snipr">snipr</a>. Every stage is in the repo as code, not just in a diagram.</sub>

**Principles I build to**

- **No long-lived credentials.** CI/CD reaches AWS through GitHub OIDC, so there are no stored access keys.
- **Everything as code.** Infrastructure in Terraform, releases in Helm, checks in CI.
- **Scan before it ships.** Trivy and Gitleaks run on every change, before anything is deployed.
- **Observable from day one.** Metrics, dashboards and alerts ship with the first release, not after the first outage.
- **Rehearse failure.** Rollbacks, backup restores and failure simulations are tested and written up.

---

### Featured work

#### Cloud & DevOps

**[snipr](https://github.com/Reno07Matthew/snipr)** · `AWS` `Terraform` `k3s` `Helm` `GitHub Actions` `Prometheus`<br>
A FastAPI + PostgreSQL URL shortener used to build a full DevSecOps platform on AWS. CI runs Ruff, pytest, Trivy and Gitleaks; CD deploys through GitHub OIDC (no stored keys), ECR and SSM with Helm auto-rollback. Includes Terraform for the VPC/EC2/IAM/S3, Grafana dashboards, Alertmanager-to-Discord alerts, S3 backups with restore tests, and documented failure simulations.

#### Security

**[VulScan](https://github.com/Reno07Matthew/VulScan)** · `Python` `Flask` `NVD API`<br>
Multithreaded port scanner with banner grabbing, regex-based service fingerprinting (SSH, HTTP, FTP), CPE 2.3 lookups against the NIST NVD API, CVSS-based risk scoring, and a local Flask dashboard. Ships with unit tests.

**[Zero-Day Detection Research](https://github.com/Reno07Matthew/Zero-Day-Detection-Research-Work)** · `Python` `scikit-learn` `Go`<br>
Research prototype for autonomous SOAR: a Random Forest / MLP detector classifies network flows and sends alerts to a Go responder that rate-limits, blocks or isolates based on model confidence. Includes the testbed, experiment logs and paper sources.

#### Data & applications

**[Fleet Turnaround & Flight Delay Analytics](https://github.com/Reno07Matthew/asg-airlines)** · `Python` `pandas` `SQLite` `Power BI`<br>
Data pipeline that validates an airline workbook, quarantines bad records, pseudonymizes passengers with HMAC-SHA256, and builds a star schema (fact and dimension tables) to CSV and SQLite with full read-back checks. Feeds a four-page Power BI report on durations, routes, airline trends and data quality.

**[FluxFinance](https://github.com/Reno07Matthew/FluxFinance)** · `React` `Vite` `Tailwind` `FastAPI` `WebSockets` `FinBERT`<br>
Market analysis app for NSE stocks and crypto. FinBERT scores news sentiment, a technical engine computes RSI, SMA/EMA, VWAP, OBV, SuperTrend and pivots, and a rule-based "Flux Verdict" combines them. Live prices stream over WebSockets; includes a strategy backtester.

**[ExpenseVault](https://github.com/Reno07Matthew/ExpenseVault)** · `Go` `PostgreSQL` `MySQL` `SQLite`<br>
Personal finance CLI and TUI in Go with multiple database backends, a custom query language, budget forecasting, anomaly detection, and an HTTP API with JWT auth and rate limiting.

---

### Toolbox

**Cloud & DevOps**<br>
<img src="https://skillicons.dev/icons?i=aws,terraform,kubernetes,docker,githubactions,jenkins,prometheus,grafana,linux,bash,git&theme=dark" alt="AWS, Terraform, Kubernetes, Docker, GitHub Actions, Jenkins, Prometheus, Grafana, Linux, Bash, Git">

**Security**<br>
![Trivy](https://img.shields.io/badge/Trivy-0E1C33?style=flat-square)
![Gitleaks](https://img.shields.io/badge/Gitleaks-0E1C33?style=flat-square)
![GitHub OIDC](https://img.shields.io/badge/GitHub_OIDC-0E1C33?style=flat-square)
![AWS IAM](https://img.shields.io/badge/AWS_IAM-0E1C33?style=flat-square)
![NVD / CVSS](https://img.shields.io/badge/NVD_%2F_CVSS-0E1C33?style=flat-square)
![ML-based detection](https://img.shields.io/badge/ML--based_detection-0E1C33?style=flat-square)

**Languages & frameworks**<br>
<img src="https://skillicons.dev/icons?i=python,go,ts,js,java,c,fastapi,flask,react,nodejs&theme=dark" alt="Python, Go, TypeScript, JavaScript, Java, C, FastAPI, Flask, React, Node.js">

**Data**<br>
<img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,sqlite&theme=dark" alt="PostgreSQL, MySQL, MongoDB, SQLite">
![Power BI](https://img.shields.io/badge/Power_BI-0E1C33?style=flat-square)
![Excel](https://img.shields.io/badge/Excel-0E1C33?style=flat-square)

---

### Currently going deeper on

- Highly available Kubernetes: multi-node clusters instead of a single k3s node
- HTTPS, authentication and rate limiting at the edge for public services
- Cloud data pipelines: moving local ETL work onto AWS storage and orchestration

---

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=Reno07Matthew&show_icons=true&hide_border=true&bg_color=0E1C33&title_color=77B7FF&icon_color=77B7FF&text_color=A9B6C8" alt="GitHub stats" height="160">
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Reno07Matthew&layout=compact&langs_count=8&hide=tex,bibtex%20style&hide_border=true&bg_color=0E1C33&title_color=77B7FF&text_color=A9B6C8" alt="Top languages" height="160">

<sub>Bengaluru, India · <a href="https://linkedin.com/in/reno-reji-matthew">LinkedIn</a> · <a href="mailto:renorejimatthew07@gmail.com">renorejimatthew07@gmail.com</a></sub>

</div>
