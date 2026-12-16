2026-12-16T19:13:59.3458080Z ##[section]Starting: Install Dependencies
2026-12-16T19:13:59.3473796Z ==============================================================================
2026-12-16T19:13:59.3473975Z Task         : Bash
2026-12-16T19:13:59.3474052Z Description  : Run a Bash script on macOS, Linux, or Windows
2026-12-16T19:13:59.3474157Z Version      : 3.282.0
2026-12-16T19:13:59.3474232Z Author       : Microsoft Corporation
2026-12-16T19:13:59.3474320Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/utility/bash
2026-12-16T19:13:59.3474603Z ==============================================================================
2026-12-16T19:13:59.8947405Z Generating script.
2026-12-16T19:13:59.9293880Z Script contents:
2026-12-16T19:13:59.9294723Z npm ci
2026-12-16T19:13:59.9332838Z [command]"C:\Program Files\Git\bin\bash.exe" -c pwd
2026-12-16T19:14:00.3110216Z /c/AG/dev/d_8/_work/_temp
2026-12-16T19:14:00.3240210Z 
2026-12-16T19:14:00.3319696Z [command]"C:\Program Files\Git\bin\bash.exe" -c pwd
2026-12-16T19:14:00.5898672Z /c/AG/dev/d_8/_work
2026-12-16T19:14:00.6000859Z 
2026-12-16T19:14:00.6011407Z ========================== Starting Command Output ===========================
2026-12-16T19:14:00.6042443Z [command]"C:\Program Files\Git\bin\bash.exe" /c/AG/dev/d_8/_work/_temp/ae4d9159-1e9f-41ff-9137-66acf72c14b9.sh
2026-12-16T19:14:09.9898807Z npm error code EUSAGE
2026-12-16T19:14:09.9961324Z npm error
2026-12-16T19:14:09.9961677Z npm error The `npm ci` command can only install with an existing package-lock.json or
2026-12-16T19:14:09.9961982Z npm error npm-shrinkwrap.json with lockfileVersion >= 1. Run an install with npm@5 or
2026-12-16T19:14:09.9962225Z npm error later to generate a package-lock.json file, then try again.
2026-12-16T19:14:09.9962424Z npm error
2026-12-16T19:14:09.9962602Z npm error Clean install a project
2026-12-16T19:14:09.9962776Z npm error
2026-12-16T19:14:09.9963170Z npm error Usage:
2026-12-16T19:14:09.9963372Z npm error npm ci
2026-12-16T19:14:09.9963692Z npm error
2026-12-16T19:14:09.9963884Z npm error Options:
2026-12-16T19:14:09.9964991Z npm error [--install-strategy <hoisted|nested|shallow|linked>] [--legacy-bundling]
2026-12-16T19:14:09.9965272Z npm error [--global-style] [--omit <dev|optional|peer> [--omit <dev|optional|peer> ...]]
2026-12-16T19:14:09.9965526Z npm error [--include <prod|dev|optional|peer> [--include <prod|dev|optional|peer> ...]]
2026-12-16T19:14:09.9965768Z npm error [--strict-peer-deps] [--foreground-scripts] [--ignore-scripts]
2026-12-16T19:14:09.9966008Z npm error [--allow-directory <all|none|root>] [--allow-file <all|none|root>]
2026-12-16T19:14:09.9966242Z npm error [--allow-git <all|none|root>] [--allow-remote <all|none|root>]
2026-12-16T19:14:09.9966496Z npm error [--allow-scripts <package-list> [--allow-scripts <package-list> ...]]
2026-12-16T19:14:09.9966750Z npm error [--strict-allow-scripts] [--dangerously-allow-all-scripts] [--no-audit]
2026-12-16T19:14:09.9966994Z npm error [--no-bin-links] [--no-fund] [--dry-run]
2026-12-16T19:14:09.9967226Z npm error [-w|--workspace <workspace-name> [-w|--workspace <workspace-name> ...]]
2026-12-16T19:14:09.9967518Z npm error [--workspaces] [--include-workspace-root] [--install-links]
2026-12-16T19:14:09.9967714Z npm error
2026-12-16T19:14:09.9967890Z npm error   --install-strategy
2026-12-16T19:14:09.9968109Z npm error     Sets the strategy for installing packages in node_modules.
2026-12-16T19:14:09.9968399Z npm error
2026-12-16T19:14:09.9968589Z npm error   --legacy-bundling
2026-12-16T19:14:09.9968816Z npm error     Instead of hoisting package installs in `node_modules`, install packages
2026-12-16T19:14:09.9969186Z npm error
2026-12-16T19:14:09.9969348Z npm error   --global-style
2026-12-16T19:14:09.9969563Z npm error     Only install direct dependencies in the top level `node_modules`,
2026-12-16T19:14:09.9969769Z npm error
2026-12-16T19:14:09.9969925Z npm error   --omit
2026-12-16T19:14:09.9970118Z npm error     Dependency types to omit from the installation tree on disk.
2026-12-16T19:14:09.9972188Z npm error
2026-12-16T19:14:09.9972360Z npm error   --include
2026-12-16T19:14:09.9972576Z npm error     Option that allows for defining which types of dependencies to install.
2026-12-16T19:14:09.9972773Z npm error
2026-12-16T19:14:09.9973183Z npm error   --strict-peer-deps
2026-12-16T19:14:09.9973448Z npm error     If set to `true`, and `--legacy-peer-deps` is not set, then _any_
2026-12-16T19:14:09.9973667Z npm error
2026-12-16T19:14:09.9974092Z npm error   --foreground-scripts
2026-12-16T19:14:09.9974303Z npm error     Run all build scripts (ie, `preinstall`, `install`, and
2026-12-16T19:14:09.9974491Z npm error
2026-12-16T19:14:09.9974672Z npm error   --ignore-scripts
2026-12-16T19:14:09.9974895Z npm error     If true, npm does not run scripts specified in package.json files.
2026-12-16T19:14:09.9975087Z npm error
2026-12-16T19:14:09.9975376Z npm error   --allow-directory
2026-12-16T19:14:09.9975626Z npm error     Limits the ability for npm to install dependencies from directories.
2026-12-16T19:14:09.9975826Z npm error
2026-12-16T19:14:09.9976001Z npm error   --allow-file
2026-12-16T19:14:09.9976230Z npm error     Limits the ability for npm to install dependencies from tarball files.
2026-12-16T19:14:09.9976423Z npm error
2026-12-16T19:14:09.9976582Z npm error   --allow-git
2026-12-16T19:14:09.9976899Z npm error     Limits the ability for npm to fetch dependencies from git references.
2026-12-16T19:14:09.9977108Z npm error
2026-12-16T19:14:09.9977274Z npm error   --allow-remote
2026-12-16T19:14:09.9977470Z npm error     Limits the ability for npm to fetch dependencies from urls.
2026-12-16T19:14:09.9977658Z npm error
2026-12-16T19:14:09.9977818Z npm error   --allow-scripts
2026-12-16T19:14:09.9978051Z npm error     Comma-separated list of packages whose install-time lifecycle scripts
2026-12-16T19:14:09.9978330Z npm error
2026-12-16T19:14:09.9978515Z npm error   --strict-allow-scripts
2026-12-16T19:14:09.9978731Z npm error     If `true`, turn the install-script policy from a warning into a hard
2026-12-16T19:14:09.9978967Z npm error
2026-12-16T19:14:09.9979137Z npm error   --dangerously-allow-all-scripts
2026-12-16T19:14:09.9979362Z npm error     If `true`, bypass the `allowScripts` policy entirely and run every
2026-12-16T19:14:09.9979548Z npm error
2026-12-16T19:14:09.9980044Z npm error   --audit
2026-12-16T19:14:09.9980469Z npm error     When "true" submit audit reports alongside the current npm command to the
2026-12-16T19:14:09.9980732Z npm error
2026-12-16T19:14:09.9980924Z npm error   --bin-links
2026-12-16T19:14:09.9981152Z npm error     Tells npm to create symlinks (or `.cmd` shims on Windows) for package
2026-12-16T19:14:09.9981359Z npm error
2026-12-16T19:14:09.9981528Z npm error   --fund
2026-12-16T19:14:09.9981738Z npm error     When "true" displays the message at the end of each `npm install`
2026-12-16T19:14:09.9981935Z npm error
2026-12-16T19:14:09.9982110Z npm error   --dry-run
2026-12-16T19:14:09.9982325Z npm error     Indicates that you don't want npm to make any changes and that it should
2026-12-16T19:14:09.9982537Z npm error
2026-12-16T19:14:09.9982716Z npm error   -w|--workspace
2026-12-16T19:14:09.9983197Z npm error     Enable running a command in the context of the configured workspaces of the
2026-12-16T19:14:09.9983421Z npm error
2026-12-16T19:14:09.9983610Z npm error   --workspaces
2026-12-16T19:14:09.9983829Z npm error     Set to true to run the command in the context of **all** configured
2026-12-16T19:14:09.9984033Z npm error
2026-12-16T19:14:09.9984218Z npm error   --include-workspace-root
2026-12-16T19:14:09.9984444Z npm error     Include the workspace root when workspaces are enabled for a command.
2026-12-16T19:14:09.9984645Z npm error
2026-12-16T19:14:09.9984821Z npm error   --install-links
2026-12-16T19:14:09.9985049Z npm error     When set file: protocol dependencies will be packed and installed as
2026-12-16T19:14:09.9985247Z npm error
2026-12-16T19:14:09.9985410Z npm error
2026-12-16T19:14:09.9986464Z npm error aliases: clean-install, ic, install-clean, isntall-clean
2026-12-16T19:14:09.9986654Z npm error
2026-12-16T19:14:09.9986823Z npm error Run "npm help ci" for more info
2026-12-16T19:14:09.9987233Z npm error A complete log of this run can be found in: C:\Users\adminbuildtfs\AppData\Local\npm-cache\_logs\2026-12-16T19_14_06_265Z-debug-0.log
2026-12-16T19:14:10.0369056Z 
2026-12-16T19:14:10.0423142Z ##[error]Bash exited with code '1'.
2026-12-16T19:14:10.0580487Z ##[section]Finishing: Install Dependencies
