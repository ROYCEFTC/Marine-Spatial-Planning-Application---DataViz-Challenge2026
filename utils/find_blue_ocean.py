"""Find the correct Blue Ocean dataset with thetao, so, uo, vo"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import copernicusmarine

# All dataset IDs within GLOBAL_ANALYSISFORECAST_PHY_001_024
candidates = [
    # Analysis/Forecast product (near-real-time)
    "cmems_mod_glo_phy_anfc_0.083deg_P1D-m",
    "cmems_mod_glo_phy_anfc_0.083deg_PT1H-m",
    # Multi-year reanalysis
    "cmems_mod_glo_phy_my_0.083deg_P1D-m",
    "cmems_mod_glo_phy_my_0.083deg_P1M-m",
    "cmems_mod_glo_phy_my_0.25deg_P1D-m",
]

for ds_id in candidates:
    print(f"\n{'='*60}")
    print(f"Checking: {ds_id}")
    print(f"{'='*60}")
    try:
        result = copernicusmarine.describe(dataset_id=ds_id)
        products = result.products if isinstance(result.products, list) else []
        for prod in products:
            for ds in getattr(prod, 'datasets', []):
                for ver in getattr(ds, 'versions', []):
                    for part in getattr(ver, 'parts', []):
                        for svc in getattr(part, 'services', []):
                            vars_list = getattr(svc, 'variables', [])
                            var_names = [v.short_name for v in vars_list]
                            has_thetao = 'thetao' in var_names
                            has_so = 'so' in var_names
                            has_uo = 'uo' in var_names
                            has_vo = 'vo' in var_names
                            if has_thetao or has_so:
                                print(f"  Service: {svc.service_name}")
                                print(f"  HAS thetao={has_thetao}, so={has_so}, uo={has_uo}, vo={has_vo}")
                                print(f"  Format: {svc.service_format}")
                                for v in vars_list:
                                    print(f"    {v.short_name:15s} | {v.standard_name:50s} | {v.units}")
                            else:
                                print(f"  Service: {svc.service_name} ({len(vars_list)} vars, no thetao/so)")
    except Exception as e:
        print(f"  ERROR: {type(e).__name__}: {str(e)[:100]}")
