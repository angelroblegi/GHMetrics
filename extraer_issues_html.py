Traceback (most recent call last):
  File "c:\Users\AROBLEDO\OneDrive - Central\Documentos\ESCANEOS\Escaneo 2026\diciembre\consulta_mes_azure.py", line 444, in <module>
    main()
    ~~~~^^
  File "c:\Users\AROBLEDO\OneDrive - Central\Documentos\ESCANEOS\Escaneo 2026\diciembre\consulta_mes_azure.py", line 424, in main
    prs_det, archivos_det, errores = recolectar(a.orgs, a.ramas, desde, hasta)
                                     ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c:\Users\AROBLEDO\OneDrive - Central\Documentos\ESCANEOS\Escaneo 2026\diciembre\consulta_mes_azure.py", line 283, in recolectar
    comp = nombre_componente(sln, ruta)
  File "c:\Users\AROBLEDO\OneDrive - Central\Documentos\ESCANEOS\Escaneo 2026\diciembre\consulta_mes_azure.py", line 230, in nombre_componente
    return posixpath.splitext(posixpath.basename(sln))[0]
           ^^^^^^^^^
NameError: name 'posixpath' is not defined. Did you forget to import 'posixpath'?
