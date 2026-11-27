"""Shared race definitions (names only — no numbers). Both passes read these names; every number comes from raw/."""
RACES = [  # key, label, year, general election dir, contest name, primary dir, DEM primary contest, REP primary contest
 dict(key='gov_2026', label='Governor', year=2026, gen='2026', contest='Governor', prim='2026_primary', pdem='DEM U.S. Senate', prep='REP U.S. Senate', main=True),
 dict(key='sen_2026', label='U.S. Senate', year=2026, gen='2026', contest='U.S. Senate', prim='2026_primary', pdem='DEM U.S. Senate', prep='REP U.S. Senate', main=True),
 dict(key='sos_2026', label='Secretary of State', year=2026, gen='2026', contest='Secretary of State', prim='2026_primary', pdem='DEM U.S. Senate', prep='REP U.S. Senate', main=True),
 dict(key='gov_2022', label='Governor', year=2022, gen='2022', contest='Governor', prim='2022_primary', pdem='U.S. Senate - DEM', prep='U.S. Senate - REP', main=False),
 dict(key='sen_2022', label='U.S. Senate', year=2022, gen='2022', contest='U.S. Senate', prim='2022_primary', pdem='U.S. Senate - DEM', prep='U.S. Senate - REP', main=False),
 dict(key='gov_2018', label='Governor', year=2018, gen='2018', contest='Governor', prim='2018_primary', pdem='Governor - DEM', prep='Governor - REP', main=False),
]
CTYPES = {'2026': ['Statewide', 'Federal'], '2026_primary': ['Statewide', 'Federal'], '2022': ['STW', 'FED'], '2022_primary': ['STW', 'FED'], '2018': ['STW', 'FED'], '2018_primary': ['STW', 'FED']}
