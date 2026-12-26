<a name="top"></a>

# Sherif Ayman

```text
BENHA BRANCH  |  DATA ANALYTICS DEPARTMENT
INTEROFFICE MEMO
------------------------------------------------------------
TO:    Whoever is hiring a data analyst intern
FROM:  Sherif Ayman, Junior Data Analyst (department of one)
DATE:  December 2026
RE:    This takes about two minutes. Please read it before
       the other 89 résumés.
------------------------------------------------------------
```

I'm a third-year Computer Science & AI student at Benha University (GPA 3.7). I take messy data, clean it, model it, and then try to say what it means in one sentence a manager would actually repeat in a meeting.

I'm looking for a data analyst internship. Remote, hybrid or on-site, Cairo is home.

| | |
|:--|:--|
| **Position** | Junior Data Analyst, B.Sc. CS & AI, expected 2028 |
| **Tools I use daily** | Power BI, DAX, Power Query, Excel/VBA, Python (pandas), SQL |
| **Languages** | Arabic (native), English (advanced) |
| **Reach me** | [Email](mailto:sherifaymanazb@gmail.com) · [LinkedIn](https://linkedin.com/in/sherifazb) · [Portfolio](https://sherifazb.github.io/) · [WhatsApp](https://wa.me/201558032223) |

> **Sticky note on the monitor:** if a total doesn't match, I say so in the report instead of picking the number I like better.

---

## Quarterly Reports

Each folder is one project. Open the ones you care about.

<details>
<summary><b>RFM Customer Segmentation</b> · Python, pandas · Champions are 42.6% of customers and 83.1% of revenue</summary>

<br>

I wrote the Recency, Frequency, Monetary logic myself in pandas, with no BI tool, because I wanted to see what sits underneath a dashboard. Every score is set against the 25th, 50th and 75th percentile.

The notebook starts with 541,909 invoice lines, and 135,080 of them have no customer id. The retail platform built on top of it runs on 814,929 transaction lines from 136,452 invoices, 7,000 customers and 133 products, and sorts customers into three segments.

The retail-deep app goes one step further: photograph a product, Gemini finds the nearest catalogue item and tells you what people usually buy with it, in Arabic or English.

</details>

<details>
<summary><b>Vodafone Qatar, churn</b> · Power BI, DAX, star schema · tickets open over 8 hours go with about 3x the churn risk</summary>

<br>

Raw, unstructured files cleaned in Power Query, then a star schema so the report stays fast. The numbers: 325M QR revenue, 3.7M subscribers, 60.1% of sales through the My Vodafone App.

</details>

<details>
<summary><b>Samsung, executive dashboard</b> · Power BI, DAX · $176.95M revenue, FY 2023 to 2024</summary>

<br>

Practice case, read the way Samsung would read it. Custom measures for Total Sales, Unit Margin % and Top-Selling Series. Margin is 27.4%, defect rate 0.63% against a 1% target. Smartphones are 56% of revenue, but televisions and appliances carry the higher margins.

</details>

<details>
<summary><b>HR attrition</b> · Power BI, DAX · 1,470 employees, 16.12% attrition</summary>

<br>

An interactive view of workforce risk in a practice case, built around the drivers of attrition and meant to be read by an HR team.

</details>

<details>
<summary><b>Banque Misr, financial patterns</b> · EDA, Power BI, Excel · 20.4% churn, 99% of leavers had complained</summary>

<br>

EDA on 10,000 public bank churn records, framed as a Banque Misr practice case. The dashboards are built so a non-technical reader can follow them.

</details>

<details>
<summary><b>Telecom churn and revenue at risk</b> · Power BI, DAX · 7,018 accounts, 26.6% churn</summary>

<br>

An Egyptian telecom dataset. The $2.87M of revenue that left with the churners is 18% of the total.

</details>

<details>
<summary><b>Automotive BI, multi-branch</b> · Excel, Power Query · EGP 204.7M net revenue</summary>

<br>

Net revenue of 204,703,150 across Cairo, Alexandria, Giza and Mansoura, plus cancellation rates, commissions and trade-in values. No BI license needed. Toyota is 62,076,500 of the total.

Known issue: the fact table is empty in the committed file, so this one cannot be refreshed from the repo.

</details>

<details>
<summary><b>B2B SaaS, customer insights and revenue risk</b> · Python, Power BI · 26.3% of MRR sits in high-risk accounts</summary>

<br>

About 470,000 records across 4 tables, cleaned in pandas, then a custom risk-scoring model and a 7-page Power BI dashboard. That is $3.31M of MRR in high-risk accounts. The action plan has 3 phases, split between Engineering, Customer Success and Product.

</details>

<details>
<summary><b>Practice cases</b> · FIFA World Cup 2026, Uber rides, teen mental health and social media</summary>

<br>

World Cup: 73 matches and 1,247 players. Uber: 150,000 Delhi rides in 2025, 93,000 completed, 27,000 cancelled by the driver, 10,500 by the customer. Teen mental health and social media is the third.

</details>

<details>
<summary><b>Freelance, real clients</b> · Excel, VBA, financial reporting</summary>

<br>

**Dubai:** replaced a manual quotation process with an Excel/VBA system and a logging archive.

**Saudi Arabia:** an 8-sheet financial reporting system for a residential property association. 1,000+ records, formula-driven statements for 40+ owners, 2 interactive dashboards.

</details>

---

## Incident Reports (filed by me, against me)

Things that didn't go as planned, written down so nobody has to find them first.

| Project | What happened |
|:--|:--|
| World Cup 2026 | The player table adds up to 205 goals. The match scores add up to 216. Check which one you're quoting. |
| Image processing | I tried 13 filters. The best one beat the blurred plate by 0.04 dB, and none of them restored edge energy (3271 to 1092). The honest result is that nothing worked. |
| free-rooms-bfcai | 16 rooms and 12 slots of 45 minutes a day, all hardcoded. It will be wrong next semester. |
| Robot arm | It only accepts a move after the board has been still for five seconds. Players find this slow. It is. |
| Automotive BI | The fact table is empty in the committed file. See above. |

---

## Performance Review

| Year | Item |
|:--|:--|
| 2026 | **1st place**, Data Analysis Challenge, Instant Software Solutions |
| 2026 | Data Analysis Training, Instant Software Solutions, 130+ hours (Power BI, DAX, Python). [Verify the certificate](https://certification.instanteg.com/certificates/check/0a584abe-c92c-43e5-8cb8-36b54e85ba82) |
| 2026 | AI & Data Science Track, DEPI with IBM, completed 15 December |
| 2024 | **5th place**, GDG Bootcamp & Competition |
| 2024 to now | Student Coordinator (volunteer) at Benha University: oral-exam logistics for 30+ students, and the person between students and professors |

---

## Currently at my desk

**Learning:** window functions and CTEs in SQL, machine learning fundamentals, regression and clustering.

**Building:** portfolio v2 (the Marvel theme is retired), more end-to-end case studies, Power BI templates other people can reuse.

**Ask me about:**
- A 5-DOF robot arm (six servos, PCA9685) that plays tic-tac-toe with minimax and loses on purpose: 45% worse moves on easy, 20% on medium, none on hard.
- Writing DAX that the next person can read.
- Turning a messy Excel file into a story.

---

## Office rules I work by

1. Check the row count before and after every join.
2. One chart, one sentence. If I can't write the sentence, the chart goes.
3. Name the thing that will break, before someone else finds it.
4. A dashboard is finished when someone who didn't build it can use it.

---

## Reply to this memo

Best way is [LinkedIn](https://linkedin.com/in/sherifazb) or [email](mailto:sherifaymanazb@gmail.com). I usually answer within a day.

*Built with مجهود and an unreasonable amount of DAX.*

[Back to top](#top)
