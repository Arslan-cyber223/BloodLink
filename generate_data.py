"""Synthetic data for the Blood Donor Finder (no real people). Run: python generate_data.py"""
import random, csv, math
random.seed(42)
LAT0, LON0 = 28.8955, 76.6066  # Rohtak
G = ['O+','B+','A+','AB+','O-','B-','A-','AB-']; W = [36,30,21,7,2,1.5,1.5,1]
FN = ['Aman','Priya','Rohit','Neha','Vikas','Pooja','Sandeep','Anita','Manoj','Kavita','Deepak','Sunita','Ravi','Meena','Ajay','Rekha']
LN = ['Sharma','Malik','Dahiya','Hooda','Yadav','Singh','Kumar','Ahlawat','Rathi','Verma']
def donor(i):
    r = 30*math.sqrt(random.random()); a = random.random()*6.283
    last = 999 if random.random() < .2 else random.randint(10, 400)
    return dict(id=i, name=f"{random.choice(FN)} {random.choice(LN)}", sex=random.choice('MF'),
        group=random.choices(G, W)[0], lat=round(LAT0+r*math.sin(a)/110.57, 5),
        lon=round(LON0+r*math.cos(a)/(111.32*math.cos(math.radians(LAT0))), 5),
        days_since_donation=last, available=int(random.random() < .75), response_rate=round(random.random(), 2))
def pairs(n):
    for _ in range(n):
        d = random.random()*30; el = int(random.random() < .7); av = int(random.random() < .75)
        rt = random.random(); ex = int(random.random() < .3)
        z = -1.2-2.5*min(d/25, 1.5)+2*el+1.5*av+2*rt+.5*ex
        yield dict(distance_km=round(d, 2), eligible=el, available=av, response_rate=round(rt, 2),
                   exact_group=ex, responded=int(random.random() < 1/(1+math.exp(-z))))
def save(name, rows):
    rows = list(rows)
    with open(f'data/{name}.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
save('donors', (donor(i) for i in range(1, 501)))
save('train_pairs', pairs(2000)); save('test_pairs', pairs(600))
