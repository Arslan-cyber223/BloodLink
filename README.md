# Blood Donor Finder (demo)
Static site: `index.html` (no build step). All data is synthetic.
## Deploy to Vercel
1. Install: `npm i -g vercel`
2. In this folder run `vercel login`, then `vercel --prod`
   (or push to GitHub and import the repo at vercel.com/new; Framework preset: Other).
## Data
`python generate_data.py` -> data/donors.csv (500), train_pairs.csv (2000), test_pairs.csv (600)
## Before real use
Real SMS OTP, a database with PostGIS, server-side auth, DPDP consent records, and request verification.

## Disclaimer
Demo project with synthetic data. Not a medical device and not for emergency use. In an emergency, contact a hospital or blood bank directly.

## License
MIT, see [LICENSE](LICENSE). Change the copyright holder name to yours before publishing.
