"""Rebuild review tables from saved measurements; no solver runs or new CFD data."""
from pathlib import Path
import csv
from scripts.expand_study import write_csv
from wedgeverify.shock import solve_weak_shock

ROOT=Path(__file__).resolve().parents[1]


def main():
    out=ROOT/'results/review';out.mkdir(exist_ok=True)
    with (ROOT/'results/verified_measurements.csv').open() as stream:
        rows=list(csv.DictReader(stream))
    truth=solve_weak_shock(2,10).as_dict()
    comparisons=[];ratios=[]
    for row in rows:
        for key in ['p2_p1','rho2_rho1','mach_2']:
            comparisons.append({'mesh':row['mesh'],'quantity':key,'theory':truth[key],
                'main_value':float(row[key]),'alternate_value':float(row['alternate_region_'+key]),
                'main_error_pct':float(row[key+'_rel_error_pct']),
                'alternate_error_pct':100*abs(float(row['alternate_region_'+key])-truth[key])/abs(truth[key])})
    for key in ['shock_angle_deg','p2_p1','rho2_rho1','mach_2']:
        errors=[float(row[key+'_abs_error']) for row in rows]
        ratios.append({'quantity':key,'coarse_over_medium_error':errors[0]/errors[1],
                       'medium_over_fine_error':errors[1]/errors[2]})
    write_csv(out/'box_comparison.csv',comparisons)
    write_csv(out/'error_ratios.csv',ratios)
    print('Updated results/review/box_comparison.csv and error_ratios.csv')


if __name__=='__main__':main()
