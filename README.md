# Real Entry Level

Finds US tech jobs and internships a student or new grad can actually get, and ranks companies by how much of their hiring is open to people with 0 to 1 years of experience.

**[Open the site](https://alydoumbia.github.io/real-entry-level/)**

## What it does
- Reads public job feeds from Greenhouse, Lever and Ashby once a day
- Pulls out the years asked for, region, field and skills, and separates required from preferred
- Lists internships with their season, and marks which expect you to return to school and which take recent grads
- Matches your resume on experience (40), region (30) and skills (30). The resume is read in your browser and never uploaded

## Run it
```
pip install -r requirements.txt
python pipeline/build.py            # real postings (add --sample for invented ones)
python -m http.server -d web 8000   # then open http://localhost:8000
python tests/test_extract.py
```
Add companies in `pipeline/companies.json`. Tokens that don't work are listed at the end of each run.

## Train the model
Clear rules handle postings that state years. A TF-IDF and logistic regression model handles the ones that don't.
```
python pipeline/label.py    # label postings yes or no, aim for 300
python pipeline/train.py    # prints model accuracy next to the rules, then saves it
```

## Publish it
1. Push to a public GitHub repo named `real-entry-level`
2. In Settings > Pages, set Source to **GitHub Actions**
3. In Actions, run **Update jobs and publish site**. After that it runs daily and fills in this page

## Limits
Many large companies use other hiring systems and aren't covered. Software reads the postings, so some results will be wrong.

## Latest jobs
<!-- jobs:start -->
### New grad
| Company | Role | Location | Posted |
|---|---|---|---|
| SpaceX | [Design Verification Engineer (Silicon Engineering)](https://boards.greenhouse.io/spacex/jobs/8971638002?gh_jid=8971638002) | Austin, TX (+2 more) | 2026-12-29 |
| SpaceX | [DFT Engineer (Silicon Engineering)](https://boards.greenhouse.io/spacex/jobs/9000974002?gh_jid=9000974002) | Austin, TX (+1 more) | 2026-12-29 |
| SpaceX | [RFIC Engineer (Starshield Silicon)](https://boards.greenhouse.io/spacex/jobs/9001199002?gh_jid=9001199002) | Hawthorne, CA | 2026-12-29 |
| Rocket Lab Corporation | [Electrical Engineer I](https://job-boards.greenhouse.io/rocketlab/jobs/8241866003) | Tempe, AZ | 2026-12-29 |
| Verkada | [Backend Engineer - Intercom](https://job-boards.greenhouse.io/verkada/jobs/5328023007) | San Mateo, CA United States | 2026-12-28 |
| SpaceX | [Embedded Software Engineer, Wireless (Starlink)](https://boards.greenhouse.io/spacex/jobs/9001002002?gh_jid=9001002002) | Redmond, WA (+1 more) | 2026-12-28 |
| SpaceX | [Maintenance & Reliability Engineer, Thermal Hardware (Starship)](https://boards.greenhouse.io/spacex/jobs/8969957002?gh_jid=8969957002) | Cape Canaveral, FL | 2026-12-28 |
| SpaceX | [Security Engineer (Blue Team)](https://boards.greenhouse.io/spacex/jobs/9000399002?gh_jid=9000399002) | Redmond, WA | 2026-12-28 |
| SpaceX | [Structural Engineer (Critical Infrastructure)](https://boards.greenhouse.io/spacex/jobs/8998100002?gh_jid=8998100002) | Hawthorne, CA | 2026-12-28 |
| Databricks | [AI FDE (Forward Deployed Engineer), Master’s/PhD New Grad (2027)](https://databricks.com/company/careers/open-positions/job?gh_jid=8975456002) | New York City, New York; San Francisco, California | 2026-12-23 |
| SpaceX | [ASIC Validation Engineer (Silicon Engineering)](https://boards.greenhouse.io/spacex/jobs/8997366002?gh_jid=8997366002) | Redmond, WA | 2026-12-22 |
| SpaceX | [Machine Learning Engineer, Ads](https://boards.greenhouse.io/spacex/jobs/8975377002?gh_jid=8975377002) | Palo Alto, CA | 2026-12-22 |
| SpaceX | [Machine Learning Engineer, Recommendation Systems](https://boards.greenhouse.io/spacex/jobs/8975375002?gh_jid=8975375002) | Palo Alto, CA | 2026-12-22 |
| SpaceX | [Security Engineer (Identity and Access Management)](https://boards.greenhouse.io/spacex/jobs/8994281002?gh_jid=8994281002) | Redmond, WA | 2026-12-21 |
| Roblox | [Software Engineer, Continuous Integration](https://careers.roblox.com/jobs/8448356?gh_jid=8448356) | San Mateo, CA, United States | 2026-12-18 |
| Twitch | [Software Engineer I, Product Engineering - Discovery & Recommendations](https://job-boards.greenhouse.io/twitch/jobs/8993679002) | San Francisco, CA | 2026-12-18 |
| Anthropic | [Associate Applied AI, Rotational Program](https://job-boards.greenhouse.io/anthropic/jobs/5446014008) | San Francisco, CA | 2026-12-18 |
| ElevenLabs | [Full-Stack Engineer (Backend Leaning) - Platform Engineering](https://jobs.ashbyhq.com/ElevenLabs/ce3d5a59-fb8c-482b-bc3f-60e44576c5e0) | Remote; Ireland; Europe; United States; United Kingdom | 2026-12-18 |
| ElevenLabs | [Full-Stack Engineer (Backend Leaning) - Payments Engineering](https://jobs.ashbyhq.com/ElevenLabs/e4e0450f-d139-4f8e-b210-2f326a680d90) | Remote; Ireland; Europe; United States; United Kingdom | 2026-12-18 |
| Etched | [Accelerator Software Engineer, Diagnostics and Debug](https://jobs.ashbyhq.com/Etched/b03b607d-88ef-4871-8496-98cfee9cef4b) | San Jose; Taipei | 2026-12-18 |
| SpaceX | [Software Engineer, Human Data](https://boards.greenhouse.io/spacex/jobs/8986955002?gh_jid=8986955002) | Palo Alto, CA | 2026-12-17 |
| SpaceX | [Software Engineer (Starshield SI)](https://boards.greenhouse.io/spacex/jobs/8980338002?gh_jid=8980338002) | Washington, DC | 2026-12-17 |
| Anduril Industries | [Associate Systems Security Engineer, Program Protection](https://boards.greenhouse.io/andurilindustries/jobs/5330155007?gh_jid=5330155007) | Costa Mesa, California, United States | 2026-12-17 |
| Twitch | [Software Engineer I, Creator Monetization](https://job-boards.greenhouse.io/twitch/jobs/8986120002) | San Francisco, CA | 2026-12-17 |
| Lyft | [Data Scientist, Algorithms - Integrity & Identity](https://app.careerpuck.com/job-board/lyft/job/8986952002?gh_jid=8986952002) | San Francisco, CA | 2026-12-16 |
| SpaceX | [Software Security Engineer, Access Control and Secrets (Starlink)](https://boards.greenhouse.io/spacex/jobs/8989833002?gh_jid=8989833002) | Hawthorne, CA (+1 more) | 2026-12-16 |
| SpaceX | [Full Stack Software Engineer (CI/CD)](https://boards.greenhouse.io/spacex/jobs/8987261002?gh_jid=8987261002) | Hawthorne, CA | 2026-12-15 |
| SpaceX | [Hardware Test Engineer (Starlink)](https://boards.greenhouse.io/spacex/jobs/8565090002?gh_jid=8565090002) | Redmond, WA | 2026-12-15 |
| SpaceX | [Software Engineer, Ground Network Systems (Starlink)](https://boards.greenhouse.io/spacex/jobs/8985662002?gh_jid=8985662002) | Redmond, WA | 2026-12-15 |
| Roblox | [[2027] Engine Software Engineer, Early Career](https://careers.roblox.com/jobs/8435831?gh_jid=8435831) | San Mateo, CA, United States | 2026-12-15 |
| Roblox | [[2027] Frontend Software Engineer, Early Career](https://careers.roblox.com/jobs/8430269?gh_jid=8430269) | San Mateo, CA, United States | 2026-12-15 |
| Roblox | [[2027] Machine Learning Engineer, Early Career](https://careers.roblox.com/jobs/8486186?gh_jid=8486186) | San Mateo, CA, United States | 2026-12-15 |
| Roblox | [[2027] Security Software Engineer, Early Career](https://careers.roblox.com/jobs/8431693?gh_jid=8431693) | San Mateo, CA, United States | 2026-12-15 |
| Robinhood | [Android Engineer, Crypto Core Trading](https://boards.greenhouse.io/robinhood/jobs/8477674?t=gh_src=&gh_jid=8477674) | Menlo Park, CA | 2026-12-14 |
| Robinhood | [Data Scientist Product, Corporate Strategy](https://boards.greenhouse.io/robinhood/jobs/8477149?t=gh_src=&gh_jid=8477149) | Menlo Park, CA | 2026-12-14 |
| Robinhood | [Software Engineer](https://boards.greenhouse.io/robinhood/jobs/8477132?t=gh_src=&gh_jid=8477132) | Menlo Park, CA | 2026-12-14 |
| SpaceX | [New Graduate Software Engineer (Starshield)](https://boards.greenhouse.io/spacex/jobs/8743440002?gh_jid=8743440002) | Hawthorne, CA | 2026-12-11 |
| Roblox | [Software Engineer, Identity and Access Management](https://careers.roblox.com/jobs/8402973?gh_jid=8402973) | San Mateo, CA, United States | 2026-12-11 |
| SpaceX | [Electrical On-orbit Hardware Reliability Engineer, Satellites (Starlink)](https://boards.greenhouse.io/spacex/jobs/8977631002?gh_jid=8977631002) | Redmond, WA | 2026-12-10 |
| SpaceX | [Software Engineer, C++ - Top Secret Clearance](https://boards.greenhouse.io/spacex/jobs/8943827002?gh_jid=8943827002) | Hawthorne, CA | 2026-12-10 |
| Roblox | [[2027] Data Scientist - PhD Early Career - Economy](https://careers.roblox.com/jobs/8379556?gh_jid=8379556) | San Mateo, CA, United States | 2026-12-10 |
| Zoox | [Software Systems Engineer - Software Health and Complexity](https://jobs.lever.co/zoox/a1ae2adb-7f66-44fd-b72a-08ae1fa2cbe3) | Foster City, CA | 2026-12-10 |
| SpaceX | [Electrical Engineer, Hardware Reliability (Starship Avionics)](https://boards.greenhouse.io/spacex/jobs/8980051002?gh_jid=8980051002) | Hawthorne, CA | 2026-12-09 |
| SpaceX | [Hardware Reliability Engineer (Starship Avionics)](https://boards.greenhouse.io/spacex/jobs/8980036002?gh_jid=8980036002) | Hawthorne, CA | 2026-12-09 |
| SpaceX | [Electrical Hardware Engineer - Optical, Satellites (Starlink)](https://boards.greenhouse.io/spacex/jobs/8975105002?gh_jid=8975105002) | Palo Alto, CA (+1 more) | 2026-12-08 |
| SpaceX | [Hardware Development Electrical Engineer (Starlink Aviation)](https://boards.greenhouse.io/spacex/jobs/8975321002?gh_jid=8975321002) | Woodinville, WA | 2026-12-08 |
| SpaceX | [Security Engineer (Application Security)](https://boards.greenhouse.io/spacex/jobs/8972637002?gh_jid=8972637002) | Palo Alto, CA | 2026-12-08 |
| SpaceX | [Security Engineer (Platform Security)](https://boards.greenhouse.io/spacex/jobs/8972642002?gh_jid=8972642002) | Palo Alto, CA | 2026-12-08 |
| SpaceX | [Software Engineer (Thermal & Fluid Analysis)](https://boards.greenhouse.io/spacex/jobs/8976476002?gh_jid=8976476002) | Starbase, TX | 2026-12-08 |
| Relativity Space | [Infrastructure Engineer I](https://boards.greenhouse.io/relativity/jobs/8975125002?gh_jid=8975125002) | Stennis Space Center, Mississippi, United States | 2026-12-08 |
| Rocket Lab Corporation | [Flight Software Engineer I](https://job-boards.greenhouse.io/rocketlab/jobs/7785980003) | Littleton, CO | 2026-12-08 |
| SpaceX | [Full Stack Software Engineer (Components - Software Tools)](https://boards.greenhouse.io/spacex/jobs/8974631002?gh_jid=8974631002) | Hawthorne, CA | 2026-12-07 |
| SpaceX | [New Graduate Engineer, Electrical - '26/'27 (Starlink/Starmind)](https://boards.greenhouse.io/spacex/jobs/8930370002?gh_jid=8930370002) | Bastrop, TX | 2026-12-07 |
| Affirm | [Software Engineer I, Backend](https://job-boards.greenhouse.io/affirm/jobs/8222697003) | Remote US | 2026-12-04 |
| SpaceX | [Design Verification Engineer (Irvine)](https://boards.greenhouse.io/spacex/jobs/8971677002?gh_jid=8971677002) | Irvine, CA | 2026-12-04 |
| SpaceX | [Site Reliability Engineer (Silicon Engineering)](https://boards.greenhouse.io/spacex/jobs/8973113002?gh_jid=8973113002) | Redmond, WA | 2026-12-04 |
| SpaceX | [Software Engineer, Network (C++)](https://boards.greenhouse.io/spacex/jobs/8967464002?gh_jid=8967464002) | Palo Alto, CA (+1 more) | 2026-12-04 |
| Coinbase | [Software Engineer](https://www.coinbase.com/careers/positions/8431792?gh_jid=8431792) | Remote - USA | 2026-12-03 |
| SpaceX | [Electrical Engineer (Raptor Avionics)](https://boards.greenhouse.io/spacex/jobs/8971867002?gh_jid=8971867002) | Hawthorne, CA | 2026-12-03 |
| SpaceX | [Software Engineer, Unified Billing](https://boards.greenhouse.io/spacex/jobs/8971811002?gh_jid=8971811002) | Palo Alto, CA | 2026-12-03 |
| Relativity Space | [Software Engineer I](https://boards.greenhouse.io/relativity/jobs/8969954002?gh_jid=8969954002) | Long Beach, California, United States | 2026-12-03 |
| SpaceX | [RF Front-End Module Design Engineer (RFIC Engineering)](https://boards.greenhouse.io/spacex/jobs/8970010002?gh_jid=8970010002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Site Reliability Engineer, Kubernetes](https://boards.greenhouse.io/spacex/jobs/8930994002?gh_jid=8930994002) | Memphis, TN (+1 more) | 2026-12-02 |
| SpaceX | [Software Engineer (Starlink Aviation)](https://boards.greenhouse.io/spacex/jobs/8968043002?gh_jid=8968043002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Software Engineer (Starlink Community)](https://boards.greenhouse.io/spacex/jobs/8968047002?gh_jid=8968047002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Software Engineer (Starlink Enterprise Products)](https://boards.greenhouse.io/spacex/jobs/8968037002?gh_jid=8968037002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Software Engineer (Starlink High-Throughput Networking)](https://boards.greenhouse.io/spacex/jobs/8968048002?gh_jid=8968048002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Software Engineer (Starlink Transit)](https://boards.greenhouse.io/spacex/jobs/8968045002?gh_jid=8968045002) | Redmond, WA | 2026-12-02 |
| SpaceX | [Software Security Engineer, Identity and Access (Starlink)](https://boards.greenhouse.io/spacex/jobs/8969418002?gh_jid=8969418002) | Hawthorne, CA (+1 more) | 2026-12-02 |
| SpaceX | [Software Security Engineer, Infrastructure (Starlink)](https://boards.greenhouse.io/spacex/jobs/8969453002?gh_jid=8969453002) | Hawthorne, CA (+1 more) | 2026-12-02 |
| Verkada | [Embedded Software Engineer - University Graduate 2027](https://job-boards.greenhouse.io/verkada/jobs/5298961007) | San Mateo, CA United States | 2026-12-01 |
| SpaceX | [Flight Software Engineer (Starlink Mobile)](https://boards.greenhouse.io/spacex/jobs/8966270002?gh_jid=8966270002) | Redmond, WA | 2026-12-01 |
| SpaceX | [GNC Software Engineer (Starship)](https://boards.greenhouse.io/spacex/jobs/8967666002?gh_jid=8967666002) | Starbase, TX | 2026-12-01 |
| SpaceX | [Software Engineer, Safety](https://boards.greenhouse.io/spacex/jobs/8966712002?gh_jid=8966712002) | Palo Alto, CA | 2026-12-01 |
| SpaceX | [Supervisor, Hardware Reliability (Starlink)](https://boards.greenhouse.io/spacex/jobs/8967074002?gh_jid=8967074002) | Bastrop, TX | 2026-12-01 |
| SpaceX | [Electrical Engineer, Power Generation](https://boards.greenhouse.io/spacex/jobs/8962586002?gh_jid=8962586002) | Memphis, TN | 2026-11-30 |
| SpaceX | [Hardware Reliability Engineer](https://boards.greenhouse.io/spacex/jobs/8962625002?gh_jid=8962625002) | Memphis, TN | 2026-11-30 |
| SpaceX | [Infrastructure Engineer (Starlink)](https://boards.greenhouse.io/spacex/jobs/8966178002?gh_jid=8966178002) | Palo Alto, CA (+2 more) | 2026-11-30 |
| SpaceX | [Mechanical Engineer, Data Center Infrastructure](https://boards.greenhouse.io/spacex/jobs/8962642002?gh_jid=8962642002) | Memphis, TN | 2026-11-30 |
| SpaceX | [Reliability Engineer, Data Center Infrastructure](https://boards.greenhouse.io/spacex/jobs/8962644002?gh_jid=8962644002) | Memphis, TN | 2026-11-30 |
| SpaceX | [Site Reliability Engineer, Observability (Starlink)](https://boards.greenhouse.io/spacex/jobs/8959037002?gh_jid=8959037002) | Redmond, WA (+3 more) | 2026-11-30 |
| SpaceX | [Software Engineer, Ads Product](https://boards.greenhouse.io/spacex/jobs/8946067002?gh_jid=8946067002) | Palo Alto, CA | 2026-11-30 |
| SpaceX | [Software Engineer, Kernels/CUDA (C++)](https://boards.greenhouse.io/spacex/jobs/8946226002?gh_jid=8946226002) | Palo Alto, CA (+1 more) | 2026-11-30 |
| SpaceX | [Software Engineer, Linux Kernel](https://boards.greenhouse.io/spacex/jobs/8946077002?gh_jid=8946077002) | Seattle, WA (+1 more) | 2026-11-30 |
| SpaceX | [Software Engineer, Training/Inference (C++)](https://boards.greenhouse.io/spacex/jobs/8946228002?gh_jid=8946228002) | Palo Alto, CA (+1 more) | 2026-11-30 |
| SpaceX | [Wireless Firmware Engineer (Starlink Mobile)](https://boards.greenhouse.io/spacex/jobs/8965830002?gh_jid=8965830002) | Palo Alto, CA (+1 more) | 2026-11-30 |
| SpaceX | [Wireless Software Engineer (Starlink)](https://boards.greenhouse.io/spacex/jobs/8966313002?gh_jid=8966313002) | Redmond, WA (+1 more) | 2026-11-30 |
| SpaceX | [Network Software Integration Engineer (Starlink)](https://boards.greenhouse.io/spacex/jobs/8962680002?gh_jid=8962680002) | Redmond, WA | 2026-11-25 |
| SpaceX | [Software Engineer, Beam Planning (Starlink)](https://boards.greenhouse.io/spacex/jobs/8962750002?gh_jid=8962750002) | Palo Alto, CA (+1 more) | 2026-11-25 |
| SpaceX | [Software Engineer, C++ (Starlink)](https://boards.greenhouse.io/spacex/jobs/8938572002?gh_jid=8938572002) | Redmond, WA (+1 more) | 2026-11-25 |
| SpaceX | [Software Engineer, Flight Software (Starship)](https://boards.greenhouse.io/spacex/jobs/8963079002?gh_jid=8963079002) | Cape Canaveral, FL (+2 more) | 2026-11-25 |
| SpaceX | [Software Engineer, High Performance Computing (Starlink)](https://boards.greenhouse.io/spacex/jobs/8962752002?gh_jid=8962752002) | Redmond, WA (+1 more) | 2026-11-25 |
| SpaceX | [Software Engineer, Low Latency Computing (Starlink)](https://boards.greenhouse.io/spacex/jobs/8962757002?gh_jid=8962757002) | Palo Alto, CA (+1 more) | 2026-11-25 |
| SpaceX | [Software Engineer, Starlink Network](https://boards.greenhouse.io/spacex/jobs/8938556002?gh_jid=8938556002) | Palo Alto, CA (+1 more) | 2026-11-25 |
| SpaceX | [Security Engineer (Detection Engineering)](https://boards.greenhouse.io/spacex/jobs/8959556002?gh_jid=8959556002) | Palo Alto, CA | 2026-11-24 |
| Anduril Industries | [Software Engineer - Command and Control A600](https://boards.greenhouse.io/andurilindustries/jobs/5287086007?gh_jid=5287086007) | Atlanta, Georgia, United States | 2026-11-24 |
| SpaceX | [Software Engineer, Ground Network (Starlink)](https://boards.greenhouse.io/spacex/jobs/8958880002?gh_jid=8958880002) | Redmond, WA | 2026-11-23 |
| Roblox | [Software Engineer, Data Tooling](https://careers.roblox.com/jobs/8395051?gh_jid=8395051) | San Mateo, CA, United States | 2026-11-23 |
| SpaceX | [Electrical Design Engineer (Starfall Avionics)](https://boards.greenhouse.io/spacex/jobs/8957885002?gh_jid=8957885002) | Hawthorne, CA | 2026-11-21 |
| SpaceX | [Electrical Systems Engineer (Falcon & Dragon)](https://boards.greenhouse.io/spacex/jobs/8957866002?gh_jid=8957866002) | Hawthorne, CA | 2026-11-21 |

### Internships
| Company | Role | Location | Posted |
|---|---|---|---|
| Waymo | [2027 Summer Intern,  MS/PhD, Machine Learning Intern](https://careers.withwaymo.com/jobs?gh_jid=8508232) | Mountain View, California | 2026-12-22 |
| Airbnb | [Data Science Intern, Guest & Host (PhD)](https://careers.airbnb.com/positions/8506861?gh_jid=8506861) | San Francisco, CA | 2026-12-21 |
| Verkada | [Hardware Engineer (Summer Co-Op 2027)](https://job-boards.greenhouse.io/verkada/jobs/5331186007) | San Mateo, CA United States | 2026-12-21 |
| Anduril Industries | [2027 Software Engineer Intern - Connected Warfare](https://boards.greenhouse.io/andurilindustries/jobs/5275839007?gh_jid=5275839007) | Washington, District of Columbia, United States | 2026-12-16 |
| Figure | [Developer Productivity Intern [Summer 2027]](https://job-boards.greenhouse.io/figureai/jobs/4736955006) | San Jose, CA | 2026-12-16 |
| Figure | [Embedded Software Engineering Intern [Summer 2027]](https://job-boards.greenhouse.io/figureai/jobs/4736969006) | San Jose, CA | 2026-12-16 |
| Instacart | [Machine Learning Engineer, PhD Intern](https://instacart.careers/job/?gh_jid=8487902) | United States - Remote | 2026-12-15 |
| Instacart | [Machine Learning PhD Intern, Economics](https://instacart.careers/job/?gh_jid=8487972) | United States - Remote | 2026-12-15 |
| Rocket Lab Corporation | [Flight Software Intern Summer 2027](https://job-boards.greenhouse.io/rocketlab/jobs/8232634003) | Long Beach, CA | 2026-12-11 |
| Waymo | [2027 Summer Intern, MS/PhD, Machine Learning Engineer](https://careers.withwaymo.com/jobs?gh_jid=8464008) | Mountain View, California | 2026-12-08 |
| Lucid Motors | [Intern, AI Strategy and Governance, Summer 2027](https://lucidmotors.com/careers/search/5290803007?gh_jid=5290803007) | Newark, CA | 2026-12-08 |
| Lucid Motors | [Intern, AI Strategy and Value Realization, Summer 2027](https://lucidmotors.com/careers/search/5290807007?gh_jid=5290807007) | Newark, CA | 2026-12-08 |
| Lucid Motors | [Intern, IT AI Engineering, Summer 2027](https://lucidmotors.com/careers/search/5290776007?gh_jid=5290776007) | Newark, CA | 2026-12-08 |
| Pinterest | [Software Engineer Intern, AI Enablement (USA)](https://www.pinterestcareers.com/jobs/?gh_jid=8443043) | San Francisco, CA, US; Seattle, WA, US | 2026-12-07 |
| Robinhood | [Software Engineering Intern, iOS (Summer 2027)](https://boards.greenhouse.io/robinhood/jobs/8417735?t=gh_src=&gh_jid=8417735) | Menlo Park, CA | 2026-12-01 |
| Lucid Motors | [Intern, IT Infrastructure, Summer 2027](https://lucidmotors.com/careers/search/5290758007?gh_jid=5290758007) | Newark, CA | 2026-12-01 |
| Datadog | [Research Science Intern (PhD)](https://careers.datadoghq.com/detail/8203657/?gh_jid=8203657) | New York, New York, USA; Pittsburgh, Pennsylvania, USA (+1 more) | 2026-11-30 |
| Zoox | [PhD Data Scientist Intern [Summer 2027]](https://jobs.lever.co/zoox/1e4756a9-74a7-4406-b5d5-6c708db9d92d) | Foster City, CA; Boston, MA | 2026-11-30 |
| Coinbase | [Security Engineer Intern](https://www.coinbase.com/careers/positions/8415869?gh_jid=8415869) | Hybrid - New York, NY | 2026-11-25 |
| Neuralink | [Electrical Test Engineer Intern](https://boards.greenhouse.io/neuralink/jobs/8197808003?gh_jid=8197808003) | South San Francisco, California, United States | 2026-11-24 |
| Lightmatter | [Design Verification, Intern Summer 2027](https://boards.greenhouse.io/lightmatter/jobs/5474684008?gh_jid=5474684008) | Mountain View, CA (+1 more) | 2026-11-24 |
| Lucid Motors | [Intern, AI/ML, Vehicle Infotainment, Summer 2027](https://lucidmotors.com/careers/search/5290923007?gh_jid=5290923007) | Newark, CA | 2026-11-20 |
| Lucid Motors | [Intern, Embedded Software, Summer 2027](https://lucidmotors.com/careers/search/5290904007?gh_jid=5290904007) | Newark, CA | 2026-11-19 |
| Lucid Motors | [Intern, Infotainment Software, Summer 2027](https://lucidmotors.com/careers/search/5290921007?gh_jid=5290921007) | Newark, CA | 2026-11-19 |
| Lucid Motors | [Intern, Motor Control Software Development and Validation Engineer, Summer 2027](https://lucidmotors.com/careers/search/5290947007?gh_jid=5290947007) | Newark, CA | 2026-11-19 |
| Lucid Motors | [Intern, Software Engineer, SDET, Summer 2027](https://lucidmotors.com/careers/search/5290911007?gh_jid=5290911007) | Newark, CA | 2026-11-19 |
| Lucid Motors | [Intern, Software QA Engineer, Infotainment, Summer 2027](https://lucidmotors.com/careers/search/5290925007?gh_jid=5290925007) | Newark, CA | 2026-11-19 |
| Crusoe | [AI Applied Research PhD Intern, Summer 2027](https://jobs.ashbyhq.com/Crusoe/8d1d162e-7bed-44fb-aff8-6af75b62937b) | San Francisco, CA - US; Sunnyvale, CA - US | 2026-11-18 |
| Anduril Industries | [2027 Machine Learning Engineer Intern](https://boards.greenhouse.io/andurilindustries/jobs/5274037007?gh_jid=5274037007) | Santa Ana, California, United States | 2026-11-17 |
| Lightmatter | [Electrical Engineering Intern - Summer 2027](https://boards.greenhouse.io/lightmatter/jobs/5473816008?gh_jid=5473816008) | Boston, MA | 2026-11-12 |
| Lightmatter | [Electrical Engineering Intern – Summer 2027](https://boards.greenhouse.io/lightmatter/jobs/5479814008?gh_jid=5479814008) | Mountain View, CA | 2026-11-12 |
| Zoox | [Data Scientist Intern [Summer 2027]](https://jobs.lever.co/zoox/0f42ac76-3821-4805-8b59-446477d1e1db) | Foster City, CA | 2026-11-12 |
| Lightmatter | [Analog Engineering Intern - Summer 2027](https://boards.greenhouse.io/lightmatter/jobs/5475081008?gh_jid=5475081008) | Boston, MA; Mountain View, CA (+1 more) | 2026-11-11 |
| Riot Games | [Machine Learning Engineering Intern (Masters/PhD) - Summer 2027](https://www.riotgames.com/en/work-with-us/job/8356771?gh_jid=8356771) | Los Angeles, USA | 2026-11-11 |
| Astranis | [Embedded Software Developer, Network/Payload Intern (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704569006) | San Francisco | 2026-11-10 |
| Riot Games | [Data Engineering Intern - Summer 2027](https://www.riotgames.com/en/work-with-us/job/8356716?gh_jid=8356716) | Los Angeles, USA | 2026-11-10 |
| Palantir | [Software Engineer, Internship - Connectivity Platform and Product](https://jobs.lever.co/palantir/130ee501-bd22-4d44-b651-39581ef97743) | New York, NY (+1 more) | 2026-11-10 |
| Etched | [Chip Simulation Software Intern](https://jobs.ashbyhq.com/Etched/27e5bd6b-9357-45f0-9e79-cfa2bf4eeba8) | San Jose | 2026-11-10 |
| Epic Games | [AI Programmer Intern](https://epicgames.com/careers/jobs/6251540004?gh_jid=6251540004) | Cary,North Carolina,United States | 2026-11-09 |
| Zoox | [AI Engineering Intern, Operational Safety [Summer 2027]](https://jobs.lever.co/zoox/0168ad29-2fd8-4c91-865c-b9fff8aa30c1) | Foster City, CA | 2026-11-07 |
| Duolingo | [AI Research Intern (PhD)](https://careers.duolingo.com/jobs/8928712002?gh_jid=8928712002) | New York, NY; Pittsburgh, PA | 2026-11-06 |
| Waymo | [2027 Summer Intern, PhD, Machine Learning - Generative World Models & Controllable Simulation](https://careers.withwaymo.com/jobs?gh_jid=8351210) | Mountain View, California, United States | 2026-11-06 |
| Astranis | [Embedded Software Developer, Network/Payload Intern (Winter 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704571006) | San Francisco | 2026-11-06 |
| Zoox | [Data Science Intern [Summer 2027]](https://jobs.lever.co/zoox/85c6aec7-8da2-445d-9c4d-812365dbce97) | Foster City, CA; Boston, MA | 2026-11-06 |
| Notion | [Software Engineering Intern, Full Stack (Summer 2027)](https://jobs.ashbyhq.com/notion/43ffba97-b64a-4c6a-ac13-c803253c9413) | San Francisco, California | 2026-11-06 |
| Notion | [Software Engineering Intern, iOS (Summer 2027)](https://jobs.ashbyhq.com/notion/27090d0f-07d3-419b-adaa-837b5e22f947) | New York, New York | 2026-11-06 |
| Etched | [Infrastructure Engineering & Projects Intern](https://jobs.ashbyhq.com/Etched/1a92048c-60e0-445b-a84e-8f008f1cf47b) | San Jose | 2026-11-06 |
| Palantir | [Software Engineer, Internship - Sovereign AI Systems](https://jobs.lever.co/palantir/cd64bcd4-50bb-4aeb-a135-4e0487ffd312) | New York, NY | 2026-11-05 |
| Palantir | [Software Engineer, Internship - Data Connectors](https://jobs.lever.co/palantir/45e4617d-d658-4b30-8dc9-378ca84a027a) | New York, NY | 2026-11-04 |
| Etched | [IA Research Engineer Intern](https://jobs.ashbyhq.com/Etched/05d67dff-a7a4-4ece-a809-3200d95e7440) | San Jose | 2026-11-04 |
| Zoox | [Hardware Engineer Intern, Manufacturing Operations [Summer 2027]](https://jobs.lever.co/zoox/53f5297a-fe30-4e1e-ab1c-96db5b23eded) | Foster City, CA | 2026-11-02 |
| Zoox | [Hardware Engineer Intern, Vehicle Development [Summer 2027]](https://jobs.lever.co/zoox/0accbf9e-9b09-4733-b495-fb6dce13ba62) | Foster City, CA | 2026-11-02 |
| Zoox | [Hardware Engineer Intern, Vehicle Systems [Summer 2027]](https://jobs.lever.co/zoox/0c32245b-f51d-40d2-8e57-a0be1b744c5b) | Foster City, CA | 2026-11-02 |
| Stripe | [Master's Machine Learning Engineer, Intern](https://stripe.com/jobs/search?gh_jid=8333074) | San Francisco, New York City, Seattle | 2026-10-30 |
| Stripe | [PhD Machine Learning Engineer, Intern](https://stripe.com/jobs/search?gh_jid=8328662) | San Francisco, New York City, Seattle | 2026-10-30 |
| Waymo | [2027 Summer Intern, PhD, Research Scientist](https://careers.withwaymo.com/jobs?gh_jid=8337719) | Mountain View, CA, USA | 2026-10-30 |
| Zoox | [PhD Software Engineer Intern, Autonomy Software [Summer 2027]](https://jobs.lever.co/zoox/7b20b929-d9a4-4995-a472-16cd4925a877) | Foster City, CA | 2026-10-30 |
| Zoox | [Software Engineer Intern, Software Platforms & Product [Summer 2027]](https://jobs.lever.co/zoox/88f6cb68-1534-44af-80db-10e43c203520) | Foster City, CA | 2026-10-30 |
| Zoox | [Software Engineer Intern, Software Systems [Summer 2027]](https://jobs.lever.co/zoox/8b32157b-ab44-4078-85ea-1d8d7b747a20) | Foster City, CA | 2026-10-30 |
| Figma | [PhD Intern, Security Engineer (2027)](https://boards.greenhouse.io/figma/jobs/6238015004?gh_jid=6238015004) | San Francisco, CA • New York, NY | 2026-10-28 |
| Waymo | [2027 Summer Intern, MS/PhD, Machine Learning, Driver Refinement Foundations](https://careers.withwaymo.com/jobs?gh_jid=8304574) | San Francisco, CA, USA (+1 more) | 2026-10-23 |
| Waymo | [2027 Summer Intern, MS/PhD, Software Engineer, ML Frameworks and Efficiency](https://careers.withwaymo.com/jobs?gh_jid=8287385) | Mountain View, CA, USA | 2026-10-23 |
| Waymo | [2027 Summer Intern, PhD, AI Foundations - Recipes](https://careers.withwaymo.com/jobs?gh_jid=8306841) | Mountain View, CA, USA | 2026-10-22 |
| Twitch | [Undergrad Software Engineering Intern (Grad Year: Spring 2028)](https://job-boards.greenhouse.io/twitch/jobs/8886748002) | San Francisco, CA | 2026-10-22 |
| Twitch | [Undergrad Software Engineering Intern (Grad Year: Winter 2027)](https://job-boards.greenhouse.io/twitch/jobs/8886605002) | San Francisco, CA | 2026-10-22 |
| Palantir | [Forward Deployed Software Engineer, Internship - Warp Speed](https://jobs.lever.co/palantir/b3d81928-6c26-432f-8a0a-36602c2eefcb) | New York, NY | 2026-10-22 |
| Waymo | [2027 Summer Intern, PhD, Machine Learning - World Models and RL Post-Training](https://careers.withwaymo.com/jobs?gh_jid=8283558) | Mountain View, California, United States | 2026-10-19 |
| Waymo | [2027 Summer Intern, PhD, Research Scientist, Visual Reasoning](https://careers.withwaymo.com/jobs?gh_jid=8292367) | Mountain View, CA, USA | 2026-10-19 |
| Scale AI | [Machine Learning Research Intern (Summer 2027)](https://job-boards.greenhouse.io/scaleai/jobs/4735665005) | New York, NY; San Francisco, CA | 2026-10-19 |
| Palantir | [Software Engineer, Internship - Query Engines](https://jobs.lever.co/palantir/da774f81-c98c-4dcf-9b9c-949fd7d90a13) | New York, NY | 2026-10-19 |
| Duolingo | [Data Scientist, Intern (PhD)](https://careers.duolingo.com/jobs/8888848002?gh_jid=8888848002) | New York, NY; Pittsburgh, PA | 2026-10-15 |
| Formlabs | [Hardware Systems Integration Intern (Summer 2027)](https://careers.formlabs.com/job/8212683/apply/?gh_jid=8212683) | Somerville, MA | 2026-10-14 |
| Waymo | [2027 Summer Intern, MS/PhD, Machine Learning, Planning/Prediction](https://careers.withwaymo.com/jobs?gh_jid=8279620) | Mountain View, CA, USA | 2026-10-13 |
| Anduril Industries | [2027 Firmware Engineer Intern](https://boards.greenhouse.io/andurilindustries/jobs/5265158007?gh_jid=5265158007) | Costa Mesa, California, United States | 2026-10-13 |
| Waymo | [2027 Summer Intern, PhD, Machine Learning, Planning/Prediction](https://careers.withwaymo.com/jobs?gh_jid=8262154) | Mountain View, CA, USA | 2026-10-08 |
| Roblox | [[2027] Applied Scientist - PhD Intern](https://careers.roblox.com/jobs/8242621?gh_jid=8242621) | San Mateo, CA, United States | 2026-10-08 |
| Roblox | [[2027] Data Scientist - PhD Intern](https://careers.roblox.com/jobs/8242619?gh_jid=8242619) | San Mateo, CA, United States | 2026-10-08 |
| Lyft | [PhD Machine Learning Software Engineer Intern (Summer 2027)](https://app.careerpuck.com/job-board/lyft/job/8817974002?gh_jid=8817974002) | San Francisco, CA | 2026-10-06 |
| Figma | [PhD Intern, AI Applied Scientist (2027)](https://boards.greenhouse.io/figma/jobs/6207801004?gh_jid=6207801004) | San Francisco, CA • New York, NY | 2026-10-05 |
| Waymo | [2027 Summer Intern, BS/MS/PhD, Software Engineer, Eval Data Infra](https://careers.withwaymo.com/jobs?gh_jid=8257205) | Mountain View, CA, USA | 2026-10-05 |
| Affirm | [Software Engineer Intern (Summer 2027), Early Career](https://job-boards.greenhouse.io/affirm/jobs/8011590003) | San Francisco, California, United States | 2026-10-02 |
| Pinterest | [Master's Data Science Internship 2027 (USA)](https://www.pinterestcareers.com/jobs/?gh_jid=8138097) | San Francisco, CA, US; Palo Alto, CA, US; Seattle, WA, US; New York, NY, US | 2026-10-01 |
| Pinterest | [Master's Machine Learning Internship 2027 (USA)](https://www.pinterestcareers.com/jobs/?gh_jid=8138090) | San Francisco, CA, US; Palo Alto, CA, US; Seattle, WA, US; New York, NY, US | 2026-10-01 |
| Pinterest | [PhD Data Science Internship 2027 (USA)](https://www.pinterestcareers.com/jobs/?gh_jid=8140169) | San Francisco, CA, US; Palo Alto, CA, US; Seattle, WA, US; New York, NY, US | 2026-10-01 |
| Pinterest | [PhD Machine Learning Internship 2027 (USA)](https://www.pinterestcareers.com/jobs/?gh_jid=8140140) | San Francisco, CA, US; Palo Alto, CA, US; Seattle, WA, US; New York, NY, US | 2026-10-01 |
| Waymo | [2027 Summer Intern, PhD, Machine Learning Research, Planning/Prediction](https://careers.withwaymo.com/jobs?gh_jid=8237997) | Mountain View, CA, USA | 2026-09-28 |
| Waymo | [2027 Summer Intern, MS/PhD, Software Engineering, Onboard Software Integrity](https://careers.withwaymo.com/jobs?gh_jid=8234161) | Mountain View, CA, USA | 2026-09-25 |
| Waymo | [2027 Summer Intern, MS/PhD, Software Engineer, Sys Intel & Machine Learning](https://careers.withwaymo.com/jobs?gh_jid=8233746) | Mountain View, CA, USA | 2026-09-25 |
| Waymo | [2027 Summer Intern, PhD, Research Scientist, Foundation Models](https://careers.withwaymo.com/jobs?gh_jid=8227640) | Mountain View, CA, USA | 2026-09-24 |
| Astranis | [Electrical Integration Intern - RF (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4715788006) | San Francisco | 2026-09-24 |
| Ramp | [Software Engineering Intern, Frontend](https://jobs.ashbyhq.com/ramp/a13ae586-f4cb-4385-8822-c42b9b54ed74) | New York, NY (HQ) | 2026-09-24 |
| Ramp | [Software Engineering Intern, Android](https://jobs.ashbyhq.com/ramp/fcf118cc-521a-4a62-9d13-945e5b6e3cb8) | New York, NY (HQ) | 2026-09-24 |
| Astranis | [FPGA Intern (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704805006) | San Francisco | 2026-09-23 |
| Astranis | [FPGA Intern (Winter 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704803006) | San Francisco | 2026-09-23 |
| Waymo | [2027 Summer Intern, PhD, Data Science](https://careers.withwaymo.com/jobs?gh_jid=8221956) | Mountain View, CA, USA; San Francisco, CA, USA | 2026-09-22 |
| Astranis | [Electrical Reliability Intern (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704784006) | San Francisco | 2026-09-22 |
| Astranis | [Flight Software Intern (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704598006) | San Francisco | 2026-09-22 |
| Astranis | [Flight Software Intern (Winter 2027)](https://job-boards.greenhouse.io/astranis/jobs/4704595006) | San Francisco | 2026-09-22 |
| Astranis | [Hardware Test Intern (Winter 2027)](https://job-boards.greenhouse.io/astranis/jobs/4707012006) | San Francisco | 2026-09-22 |
| Astranis | [Software Engineer Backend Intern (Summer 2027)](https://job-boards.greenhouse.io/astranis/jobs/4705214006) | San Francisco, CA | 2026-09-22 |
<!-- jobs:end -->
