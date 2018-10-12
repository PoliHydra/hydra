```
python ../../hydra-utils/gencoh.py 0.00075 0.00975 0.0157 2600 --hydrogen _coh.inp
abaqus j=H_k datacheck memory="8 gb"
abaqus python ../../abapython/mkmap.py H_k
abaqus python ../../abapython/mkjac.py H_k
abaqus j=H_k input=H user=hydra_k.f
```

Aggiungere `back memory="8 gb"`
