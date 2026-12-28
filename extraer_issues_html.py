2026-12-28T21:14:08.5234299Z ##[section]Starting: Checkout AEL.Auditoria.Libreria@main to s/.dependencies/AEL.Auditoria.Libreria
2026-12-28T21:14:08.5443815Z ==============================================================================
2026-12-28T21:14:08.5444044Z Task         : Get sources
2026-12-28T21:14:08.5444135Z Description  : Get sources from a repository. Supports Git, TfsVC, and SVN repositories.
2026-12-28T21:14:08.5444269Z Version      : 1.0.0
2026-12-28T21:14:08.5444364Z Author       : Microsoft
2026-12-28T21:14:08.5444451Z Help         : [More Information](https://go.microsoft.com/fwlink/?LinkId=798199)
2026-12-28T21:14:08.5444580Z ==============================================================================
2026-12-28T21:14:09.2814070Z Repository is current at 'C:\AG\dev\d_9\_work\53\s\AEL.Auditoria.Libreria', move to 'C:\AG\dev\d_9\_work\53\s\.dependencies\AEL.Auditoria.Libreria'.
2026-12-28T21:14:09.3174640Z ##[warning]Unable move and reuse existing repository to required location.
2026-12-28T21:14:09.3233928Z Repository will be located at 'C:\AG\dev\d_9\_work\53\s\.dependencies\AEL.Auditoria.Libreria'.
2026-12-28T21:14:09.3647929Z Syncing repository: AEL.Auditoria.Libreria (git)
2026-12-28T21:14:09.3872028Z Prepending Path environment variable with directory containing 'git.exe'.
2026-12-28T21:14:09.3989242Z ##[command]git version
2026-12-28T21:14:09.7543814Z git version 2.50.1.windows.1
2026-12-28T21:14:09.7608525Z ##[command]git lfs version
2026-12-28T21:14:10.4444478Z git-lfs/3.4.0 (GitHub; windows amd64; go 1.20.6; git d06d6e9e)
2026-12-28T21:14:10.4609784Z ##[command]git init "C:\AG\dev\d_9\_work\53\s\.dependencies\AEL.Auditoria.Libreria"
2026-12-28T21:14:10.8716778Z Initialized empty Git repository in C:/AG/dev/d_9/_work/53/s/.dependencies/AEL.Auditoria.Libreria/.git/
2026-12-28T21:14:10.8850253Z ##[command]git remote add origin https://AEL-Fanaia@dev.azure.com/AEL-Fanaia/Auditoria%AZP2520Nova/_git/AEL.Auditoria.Libreria
2026-12-28T21:14:11.2594834Z ##[command]git sparse-checkout disable
2026-12-28T21:14:11.6554500Z ##[command]git config gc.auto 0
2026-12-28T21:14:12.0119552Z ##[command]git config core.longpaths true
2026-12-28T21:14:12.0295423Z ##[command]git config --get-all http.https://AEL-Fanaia@dev.azure.com/AEL-Fanaia/Auditoria%AZP2520Nova/_git/AEL.Auditoria.Libreria.extraheader
2026-12-28T21:14:12.3179816Z ##[command]git config --get-all http.extraheader
2026-12-28T21:14:12.7284791Z ##[command]git config --get-regexp .*extraheader
2026-12-28T21:14:13.0786666Z ##[command]git config --get-all http.proxy
2026-12-28T21:14:13.4282618Z ##[command]git config http.version HTTP/1.1
2026-12-28T21:14:13.7998672Z ##[command]git config --get-all remote.origin.promisor
2026-12-28T21:14:14.1483624Z ##[command]git config --get-all remote.origin.partialclonefilter
2026-12-28T21:14:14.5168828Z ##[command]git --config-env=http.extraheader=env_var_http.extraheader fetch --force --tags --prune --prune-tags --progress --no-recurse-submodules origin
2026-12-28T21:14:16.3574645Z remote: TF401019: The Git repository with name or identifier AEL.Auditoria.Libreria does not exist or you do not have permissions for the operation you are attempting.
2026-12-28T21:14:16.3576888Z fatal: repository 'https://dev.azure.com/AEL-Fanaia/Auditoria%20Nova/_git/AEL.Auditoria.Libreria/' not found
2026-12-28T21:14:16.4235066Z ##[warning]Git fetch failed with exit code 128, back off 8.118 seconds before retry.
2026-12-28T21:14:24.5255212Z ##[command]git --config-env=http.extraheader=env_var_http.extraheader fetch --force --tags --prune --prune-tags --progress --no-recurse-submodules origin
2026-12-28T21:14:26.5060713Z remote: TF401019: The Git repository with name or identifier AEL.Auditoria.Libreria does not exist or you do not have permissions for the operation you are attempting.
2026-12-28T21:14:26.5063752Z fatal: repository 'https://dev.azure.com/AEL-Fanaia/Auditoria%20Nova/_git/AEL.Auditoria.Libreria/' not found
2026-12-28T21:14:26.5766939Z ##[warning]Git fetch failed with exit code 128, back off 1.979 seconds before retry.
2026-12-28T21:14:28.5248672Z ##[command]git --config-env=http.extraheader=env_var_http.extraheader fetch --force --tags --prune --prune-tags --progress --no-recurse-submodules origin
2026-12-28T21:14:30.3083405Z remote: TF401019: The Git repository with name or identifier AEL.Auditoria.Libreria does not exist or you do not have permissions for the operation you are attempting.
2026-12-28T21:14:30.3083951Z fatal: repository 'https://dev.azure.com/AEL-Fanaia/Auditoria%20Nova/_git/AEL.Auditoria.Libreria/' not found
2026-12-28T21:14:30.4356581Z ##[error]Git fetch failed with exit code: 128
2026-12-28T21:14:30.4373970Z ##[section]Finishing: Checkout AEL.Auditoria.Libreria@main to s/.dependencies/AEL.Auditoria.Libreria
