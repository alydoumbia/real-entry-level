# Real Entry Level

Finds US tech jobs and internships a student or new grad can actually get, and ranks companies by how much of their hiring is open to people with 0 to 1 years of experience.

**[Open the site](https://YOUR-USERNAME.github.io/real-entry-level/)**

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
Run the pipeline to fill this in.
<!-- jobs:end -->
