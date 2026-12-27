const chosen=data.find(r=>r.month===v.period && r.size===v.home)
const cap=12*Number(v.salary)*Number(v.share)/100
const report=[['New · lower quartile',chosen.new_p25],['New · midpoint',chosen.new_mid],['New · upper quartile',chosen.new_p75],['Renewal · midpoint',chosen.renew_mid]]
const details=report.map(([label,rent])=>[label,f(rent,0),pct(100*rent/(12*v.salary)),f(rent*100/(12*v.share),0),f(cap-rent,2)])
const margin=cap-chosen.new_mid
view([['New lease · coverage points',f(100*cap/chosen.new_mid)],['Pay for new lease · AED/mo',f(chosen.new_mid*100/(12*v.share),0)],['Pay for renewal · AED/mo',f(chosen.renew_mid*100/(12*v.share),0)]],
 'In '+v.period+', a yearly budget of AED '+f(cap)+' leaves '+(margin>=0?'a surplus':'a shortfall')+' of AED '+f(Math.abs(margin))+' against the modelled new lease midpoint. Coverage and required pay are rounded. Check the annual surplus or shortfall for close cases. The model moves period medians and quartiles with citywide indices.',
 ['Modelled lease','Rent AED/yr','Share of pay','Pay needed AED/mo','Budget less rent AED/yr'],details,'New · midpoint')
