"""Set design budget estimator."""
import math
class Estimate:
    def __init__(self,contingency_pct=10,tax_pct=18):
        self.items=[]; self.labour=[]; self.contingency_pct=contingency_pct; self.tax_pct=tax_pct
    def material(self,name,qty,unit_cost): self.items.append((name,qty,unit_cost,qty*unit_cost))
    def add_labour(self,task,hours,rate): self.labour.append((task,hours,rate,hours*rate))
    def paint_litres(self,area_sqm,coats=2,coverage=10):
        return math.ceil(area_sqm*coats/coverage)
    def subtotal(self): return sum(i[3] for i in self.items)+sum(l[3] for l in self.labour)
    def total(self):
        s=self.subtotal(); with_cont=s*(1+self.contingency_pct/100)
        return round(with_cont*(1+self.tax_pct/100),2)
    def per_show(self,shows): return round(self.total()/shows,2)

if __name__=="__main__":
    e=Estimate()
    e.material("Plywood sheets",18,1450); e.material("Timber battens",60,220)
    e.material("Canvas backdrop",1,8500); e.material("Hardware & screws",1,3200)
    litres=e.paint_litres(85); e.material(f"Paint ({litres}L)",litres,420)
    e.add_labour("Carpentry",40,350); e.add_labour("Scenic painting",24,400)
    print("=== Set Design Budget Estimator ===")
    for name,qty,unit,total in e.items: print(f"  {name:<22} x{qty:<4} Rs{total:,}")
    for task,hours,rate,total in e.labour: print(f"  {task:<22} {hours}h    Rs{total:,}")
    print(f"Subtotal Rs{e.subtotal():,} | +{e.contingency_pct}% contingency +{e.tax_pct}% tax")
    print(f"TOTAL Rs{e.total():,.2f} | per show over 12 shows: Rs{e.per_show(12):,.2f}")
