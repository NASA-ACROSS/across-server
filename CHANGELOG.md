# Changelog

## [2.1.0](https://github.com/NASA-ACROSS/across-server/compare/v2.0.2...v2.1.0) (2026-12-31)


### Features

* add IDIA VizieR mirror to astropy coordinate name resolver ([#933](https://github.com/NASA-ACROSS/across-server/issues/933)) ([0dd9a40](https://github.com/NASA-ACROSS/across-server/commit/0dd9a40ccdbb81331d94d2faa92d9fc69c419b75))
* add Pandora star tracker constraints ([#925](https://github.com/NASA-ACROSS/across-server/issues/925)) ([86aa18a](https://github.com/NASA-ACROSS/across-server/commit/86aa18ac73d64d198ad8b2042f4e3fce9bf64a1f))
* add setting to hide fermi observations ([#909](https://github.com/NASA-ACROSS/across-server/issues/909)) ([91ba43e](https://github.com/NASA-ACROSS/across-server/commit/91ba43e692bf712a6411e21c08d81c9e0f38bb9c))


### Bug Fixes

* add telescope setting and disable fermi schedule retrieval ([#902](https://github.com/NASA-ACROSS/across-server/issues/902)) ([b4537be](https://github.com/NASA-ACROSS/across-server/commit/b4537be04f2518b0b3f825582837260d6f4f7532))

## [2.0.2](https://github.com/NASA-ACROSS/across-server/compare/v2.0.1...v2.0.2) (2026-11-23)


### Bug Fixes

* **vis-calc:** rm trailing '/' ([#894](https://github.com/NASA-ACROSS/across-server/issues/894)) ([0b5e88e](https://github.com/NASA-ACROSS/across-server/commit/0b5e88ef4f58b08958740dbd5c1cedf3509c4784))

## [2.0.1](https://github.com/NASA-ACROSS/across-server/compare/v2.0.0...v2.0.1) (2026-11-20)


### Miscellaneous Chores

* release 2.0.1 ([f5b06e7](https://github.com/NASA-ACROSS/across-server/commit/f5b06e7487600c229ed2b39a32d237b748272d11))

## [2.0.0](https://github.com/NASA-ACROSS/across-server/compare/v1.11.1...v2.0.0) (2026-11-17)


### ⚠ BREAKING CHANGES

* replace put with patch ([#821](https://github.com/NASA-ACROSS/across-server/issues/821))

### Features

* add AWS credentials configuration and ECR login steps to prevent rate limiting ([#847](https://github.com/NASA-ACROSS/across-server/issues/847)) ([b0959c1](https://github.com/NASA-ACROSS/across-server/commit/b0959c158846b1384041f5cc13f43f98309d859f))
* add proper motion fields to observation requests ([#875](https://github.com/NASA-ACROSS/across-server/issues/875)) ([7e3b719](https://github.com/NASA-ACROSS/across-server/commit/7e3b719d879f89fed9319ba5783cb2395c33b919))
* add submitted_by to obs req model and schema ([#795](https://github.com/NASA-ACROSS/across-server/issues/795)) ([f1df31f](https://github.com/NASA-ACROSS/across-server/commit/f1df31f69f3c8cb67ae52d442fca5c91af3007cc))
* simplify observation request versions interface, return current version in versions list ([#809](https://github.com/NASA-ACROSS/across-server/issues/809)) ([6cf2c16](https://github.com/NASA-ACROSS/across-server/commit/6cf2c1694259cb1a130c67b7df411a66cb70d27d))
* update migration for updating pandora complex constraint ([#740](https://github.com/NASA-ACROSS/across-server/issues/740)) ([5332139](https://github.com/NASA-ACROSS/across-server/commit/5332139d5e3cf4aab551093d022a6732425a4d91))


### Bug Fixes

* add back daytime constraint for ground-based observatories ([#780](https://github.com/NASA-ACROSS/across-server/issues/780)) ([c1e3af1](https://github.com/NASA-ACROSS/across-server/commit/c1e3af181c17ea4e1c9812b18affe224a751466c))
* add feat2 and qa env to enum list ([#801](https://github.com/NASA-ACROSS/across-server/issues/801)) ([e40c5e0](https://github.com/NASA-ACROSS/across-server/commit/e40c5e003f6d81f9e93e304aa1888bce3b50f995))
* add instrument setting and disable fermi for vis calc ([#884](https://github.com/NASA-ACROSS/across-server/issues/884)) ([5651297](https://github.com/NASA-ACROSS/across-server/commit/5651297d3de70763f0dff73a64d41bcb719198ff))
* add XFF_DEPTH to account for rev proxy config ([#810](https://github.com/NASA-ACROSS/across-server/issues/810)) ([8962274](https://github.com/NASA-ACROSS/across-server/commit/896227407957e1b6e9e9f3248f98d1e8e108e4ce))
* create_env variable names, pin postgis container to v16 locally ([#849](https://github.com/NASA-ACROSS/across-server/issues/849)) ([061479e](https://github.com/NASA-ACROSS/across-server/commit/061479e046be6c8153bd7368db4192f642dcb513))
* improve observation contains_point query speed and fix bug ([#812](https://github.com/NASA-ACROSS/across-server/issues/812)) ([d30493d](https://github.com/NASA-ACROSS/across-server/commit/d30493d8faa462904ec13900dffbd2afe2803b99))
* obs req prevent overwriting stale edits ([#829](https://github.com/NASA-ACROSS/across-server/issues/829)) ([228d1eb](https://github.com/NASA-ACROSS/across-server/commit/228d1ebc310bc1baa881c056e79e0f6e5d6ec977))
* **obsreq:** version sort order for null modified_on ([#833](https://github.com/NASA-ACROSS/across-server/issues/833)) ([b4b835e](https://github.com/NASA-ACROSS/across-server/commit/b4b835ef0c0eb96a466bc67d8a4cbf9698611a41))
* prevent updates in POST ([#811](https://github.com/NASA-ACROSS/across-server/issues/811)) ([33ae8ae](https://github.com/NASA-ACROSS/across-server/commit/33ae8ae7d634f1d4ce50504de1ffc09497afd866))
* redact based on latest version ([#836](https://github.com/NASA-ACROSS/across-server/issues/836)) ([e4f3ace](https://github.com/NASA-ACROSS/across-server/commit/e4f3acedb70c07d77aecc1de907bead58cf3a507))
* redirect with root path ([#853](https://github.com/NASA-ACROSS/across-server/issues/853)) ([c3dc5ff](https://github.com/NASA-ACROSS/across-server/commit/c3dc5ffdeee7273f1246b90f845320779d43df88))
* replace put with patch ([#821](https://github.com/NASA-ACROSS/across-server/issues/821)) ([58ada2a](https://github.com/NASA-ACROSS/across-server/commit/58ada2aa61bc3e45e0d9e75c12d62660a6128d92))
* resolve deprecated usage of root_path as fastapi init var ([#854](https://github.com/NASA-ACROSS/across-server/issues/854)) ([d65ebf8](https://github.com/NASA-ACROSS/across-server/commit/d65ebf804fb97eae3586d4d99e1d8527f3cc0aee))
* update ecspresso workflow reference to ecs-with-atmos branch ([87071fb](https://github.com/NASA-ACROSS/across-server/commit/87071fbea126aa987dce9e8967aee510a0430781))
* update ecspresso workflow reference to ecs-with-atmos branch ([3a75dc1](https://github.com/NASA-ACROSS/across-server/commit/3a75dc1f600c7efb7059d495d9de4dbf1a00b748))
* update ecspresso workflow reference to specific branch ([046f41f](https://github.com/NASA-ACROSS/across-server/commit/046f41f7df8da4f61d5a0680f578bdfaa63c6435))
* update email and tld lists from param store each access ([#814](https://github.com/NASA-ACROSS/across-server/issues/814)) ([f4d13f5](https://github.com/NASA-ACROSS/across-server/commit/f4d13f5289f077580a6d452a72df4df69a9d7035))


### Documentation

* use redoc for deployed envs ([#832](https://github.com/NASA-ACROSS/across-server/issues/832)) ([5e93387](https://github.com/NASA-ACROSS/across-server/commit/5e933877d97ad0dd02fa777ddc7225877f963a89))

## [1.11.1](https://github.com/NASA-ACROSS/across-server/compare/v1.11.0...v1.11.1) (2026-09-11)


### Bug Fixes

* send an email to register when logging in with unknown email ([#767](https://github.com/NASA-ACROSS/across-server/issues/767)) ([bb6134a](https://github.com/NASA-ACROSS/across-server/commit/bb6134a16cc0a961c565e38976f526f5d42bd699))
* send dupe register email and rm ref to API key ([fe431ed](https://github.com/NASA-ACROSS/across-server/commit/fe431eda946e279ddfc93e2a9b13a5d98f6af697))
* send email when dupe email used to register and rm ref to API key ([#768](https://github.com/NASA-ACROSS/across-server/issues/768)) ([fe431ed](https://github.com/NASA-ACROSS/across-server/commit/fe431eda946e279ddfc93e2a9b13a5d98f6af697))

## [1.11.0](https://github.com/NASA-ACROSS/across-server/compare/v1.10.0...v1.11.0) (2026-08-31)


### Features

* add is_observation_request_enabled to Instrument and TelescopeInstrument schemas ([#737](https://github.com/NASA-ACROSS/across-server/issues/737)) ([2bee3a3](https://github.com/NASA-ACROSS/across-server/commit/2bee3a3f300a7ee426f0fab439f507cb1f983677))
* prepare core-server to support SES email sending ([#685](https://github.com/NASA-ACROSS/across-server/issues/685)) ([f5b4c62](https://github.com/NASA-ACROSS/across-server/commit/f5b4c62f4b3d498186621c44bdbe405ecf5e1349))


### Bug Fixes

* add login route rate limit ([#757](https://github.com/NASA-ACROSS/across-server/issues/757)) ([7047b84](https://github.com/NASA-ACROSS/across-server/commit/7047b84eac38400346e1e90586a4700daaece48a))
* get group throws 500 when a group has an invited user ([#738](https://github.com/NASA-ACROSS/across-server/issues/738)) ([efafb95](https://github.com/NASA-ACROSS/across-server/commit/efafb9595b13c29cdf2bb830be5df59a7f5769ea))
* observation request create date range validator coupled to observation response serializer ([#753](https://github.com/NASA-ACROSS/across-server/issues/753)) ([8cba08a](https://github.com/NASA-ACROSS/across-server/commit/8cba08a152ee0df5f7d9ef2fbf7c34e000054154))

## [1.10.0](https://github.com/NASA-ACROSS/across-server/compare/v1.9.0...v1.10.0) (2026-08-13)


### Features

* add observation request router, schemas, service, and access ([#658](https://github.com/NASA-ACROSS/across-server/issues/658)) ([65c590c](https://github.com/NASA-ACROSS/across-server/commit/65c590c2a5ae658833f29b56391af3f8e54172c8))
* **migration:** add blackcat observatory migration ([#682](https://github.com/NASA-ACROSS/across-server/issues/682)) ([6c75c01](https://github.com/NASA-ACROSS/across-server/commit/6c75c013332352dadfbc6f2ab59135f24ad6f222))


### Bug Fixes

* correct jwst visibility constraints ([cb4a0d3](https://github.com/NASA-ACROSS/across-server/commit/cb4a0d369aedfffabd1408ef7d54b102c790bc23))
* correct JWST visibility constraints ([#715](https://github.com/NASA-ACROSS/across-server/issues/715)) ([cb4a0d3](https://github.com/NASA-ACROSS/across-server/commit/cb4a0d369aedfffabd1408ef7d54b102c790bc23))
* **tests:** add parse ip tests ([eeefbe9](https://github.com/NASA-ACROSS/across-server/commit/eeefbe9f357300dfaa6b9f1a523265caf9d23257))
* visibility calculator service fix for 0.0 dec ([#702](https://github.com/NASA-ACROSS/across-server/issues/702)) ([b817de1](https://github.com/NASA-ACROSS/across-server/commit/b817de17e02746fc5261f28132fecd6542fdd230))
* **visibility:** update HST constraints for reduced gyro mode ([#723](https://github.com/NASA-ACROSS/across-server/issues/723)) ([83501fd](https://github.com/NASA-ACROSS/across-server/commit/83501fd8c7035d6a470a7813c23ef942ed10cb39))

## [1.9.0](https://github.com/NASA-ACROSS/across-server/compare/v1.8.1...v1.9.0) (2026-07-24)


### Features

* limit pagination params and return empty array when out of bounds ([#690](https://github.com/NASA-ACROSS/across-server/issues/690)) ([d2922bb](https://github.com/NASA-ACROSS/across-server/commit/d2922bb14551ee05095b58871c0f46ffb11566ab))


### Bug Fixes

* log correct ip ([#693](https://github.com/NASA-ACROSS/across-server/issues/693)) ([412c57d](https://github.com/NASA-ACROSS/across-server/commit/412c57d82ec380a3295a4db84c7608841a541028))

## [1.8.1](https://github.com/NASA-ACROSS/across-server/compare/v1.8.0...v1.8.1) (2026-07-23)


### Bug Fixes

* **db:** add/rename missing indexes in models.py ([#675](https://github.com/NASA-ACROSS/across-server/issues/675)) ([4d4cdcb](https://github.com/NASA-ACROSS/across-server/commit/4d4cdcb5ccd3e56d0c88636114fbf1f0b10eb6b9))
* **rate-limit:** use x-forwarded-for for non-frontend requests ([#688](https://github.com/NASA-ACROSS/across-server/issues/688)) ([dd60150](https://github.com/NASA-ACROSS/across-server/commit/dd6015078693dbce3f493cad954ba7406bdd36b0))

## [1.8.0](https://github.com/NASA-ACROSS/across-server/compare/v1.7.2...v1.8.0) (2026-07-09)


### Features

* **seed:** add local treedome automation service account with schedule write for sandy seeded user ([443ac46](https://github.com/NASA-ACROSS/across-server/commit/443ac46685a617cd7aa94dcf8dabe3a7d9e3915d))
* **seed:** add local treedome automation service account with schedule write for sandy seeded user ([#644](https://github.com/NASA-ACROSS/across-server/issues/644)) ([443ac46](https://github.com/NASA-ACROSS/across-server/commit/443ac46685a617cd7aa94dcf8dabe3a7d9e3915d))


### Bug Fixes

* **sql:** reduce sql cascades ([#657](https://github.com/NASA-ACROSS/across-server/issues/657)) ([d1b05cb](https://github.com/NASA-ACROSS/across-server/commit/d1b05cb4f6600dcb5b86da4fcfbe46b96b563bb1))

## [1.7.2](https://github.com/NASA-ACROSS/across-server/compare/v1.7.1...v1.7.2) (2026-06-18)


### Bug Fixes

* **auth:** pull secrets from ssm ([#632](https://github.com/NASA-ACROSS/across-server/issues/632)) ([67fef96](https://github.com/NASA-ACROSS/across-server/commit/67fef96eac46591554c447f7a29ee125ba5d3aae))

## [1.7.1](https://github.com/NASA-ACROSS/across-server/compare/v1.7.0...v1.7.1) (2026-06-18)


### Bug Fixes

* revise migrations to be rerun on deploy ([#630](https://github.com/NASA-ACROSS/across-server/issues/630)) ([61bf38a](https://github.com/NASA-ACROSS/across-server/commit/61bf38a747aa5f720ebebe05999dda50f3d6c38d))

## [1.7.0](https://github.com/NASA-ACROSS/across-server/compare/v1.6.0...v1.7.0) (2026-06-18)


### Features

* **db:** add observation request tables to models ([#614](https://github.com/NASA-ACROSS/across-server/issues/614)) ([e99dc05](https://github.com/NASA-ACROSS/across-server/commit/e99dc0554190796a797fa9e002e39a55bc9769e7))
* enable proxy-headers ([#626](https://github.com/NASA-ACROSS/across-server/issues/626)) ([d880d37](https://github.com/NASA-ACROSS/across-server/commit/d880d37c5a923a23cdebcbd47cd45bf5d51f0c58))


### Bug Fixes

* **migrations:** update the pandora data migration ([#629](https://github.com/NASA-ACROSS/across-server/issues/629)) ([a9a71f7](https://github.com/NASA-ACROSS/across-server/commit/a9a71f7c922d30932af32e94e5d5b8c2949ddc5a))

## [1.6.0](https://github.com/NASA-ACROSS/across-server/compare/v1.5.1...v1.6.0) (2026-06-15)


### Features

* add group to group role read schema, rename snake case routes to kebab case ([#561](https://github.com/NASA-ACROSS/across-server/issues/561)) ([f9402d3](https://github.com/NASA-ACROSS/across-server/commit/f9402d3202fd3630595b070aadf2e949c78b7c0e))

## [1.5.1](https://github.com/NASA-ACROSS/across-server/compare/v1.5.0...v1.5.1) (2026-06-10)


### Bug Fixes

* add schedule id idx on observation ([#622](https://github.com/NASA-ACROSS/across-server/issues/622)) ([bea91f6](https://github.com/NASA-ACROSS/across-server/commit/bea91f680bca80604c6d53f8a92b84e25834058f))

## [1.5.0](https://github.com/NASA-ACROSS/across-server/compare/v1.4.0...v1.5.0) (2026-05-27)


### Features

* add BrokerEvent and BrokerAlert models and endpoints ([#568](https://github.com/NASA-ACROSS/across-server/issues/568)) ([0326a44](https://github.com/NASA-ACROSS/across-server/commit/0326a44d6c162fef86b4eb3fdf7ed462e2358ae1))
* add frontend service account ([ab7c2d8](https://github.com/NASA-ACROSS/across-server/commit/ab7c2d898a0fda597941216fa00558b49c3a96b6))
* add SPARCS observatory data migration ([#608](https://github.com/NASA-ACROSS/across-server/issues/608)) ([a7d6148](https://github.com/NASA-ACROSS/across-server/commit/a7d6148b8fe3a70a66b36ba18b4a3c14babc6db6))
* **auth:** add frontend system service account ([#515](https://github.com/NASA-ACROSS/across-server/issues/515)) ([ab7c2d8](https://github.com/NASA-ACROSS/across-server/commit/ab7c2d898a0fda597941216fa00558b49c3a96b6))
* **observation:** add point overlap observation footprint endpoint ([#587](https://github.com/NASA-ACROSS/across-server/issues/587)) ([867f4bb](https://github.com/NASA-ACROSS/across-server/commit/867f4bb20038372e2dba070f7b6755d72db998d0))
* **telescope:** adding observatory qps to telescope get many ([#595](https://github.com/NASA-ACROSS/across-server/issues/595)) ([7fae08c](https://github.com/NASA-ACROSS/across-server/commit/7fae08c9b8e21b8f7c6e112f2d7fe868b7bfa7c1))


### Bug Fixes

* **auth:** 401 auth error code for mismatch creds ([#553](https://github.com/NASA-ACROSS/across-server/issues/553)) ([ab7c2d8](https://github.com/NASA-ACROSS/across-server/commit/ab7c2d898a0fda597941216fa00558b49c3a96b6))

## [1.4.0](https://github.com/NASA-ACROSS/across-server/compare/v1.3.2...v1.4.0) (2026-05-11)


### Features

* add euclid observatory data migration ([#575](https://github.com/NASA-ACROSS/across-server/issues/575)) ([1d30299](https://github.com/NASA-ACROSS/across-server/commit/1d302994b4267f2447aace0b2539ce148955250f))
* add frontend service account ([f5e1509](https://github.com/NASA-ACROSS/across-server/commit/f5e1509cab713da9854afe7bd437477ca7a1f232))
* add spherex data migration ([#573](https://github.com/NASA-ACROSS/across-server/issues/573)) ([58e061f](https://github.com/NASA-ACROSS/across-server/commit/58e061f1a6ed278629af296823b0c943214f5078))
* add xrism observatory data ([#581](https://github.com/NASA-ACROSS/across-server/issues/581)) ([6e9b83c](https://github.com/NASA-ACROSS/across-server/commit/6e9b83cb15610309707a9c0ef6116bcbe85fa614))
* **auth:** add frontend system service account ([#515](https://github.com/NASA-ACROSS/across-server/issues/515)) ([f5e1509](https://github.com/NASA-ACROSS/across-server/commit/f5e1509cab713da9854afe7bd437477ca7a1f232))
* **config:** remove api root path prefix to support new domain ([#585](https://github.com/NASA-ACROSS/across-server/issues/585)) ([ab3c6fb](https://github.com/NASA-ACROSS/across-server/commit/ab3c6fbe9321095598888c1e1599f659fc9b7859))
* **migrations:** adding pandora observatory migration ([#574](https://github.com/NASA-ACROSS/across-server/issues/574)) ([5490eae](https://github.com/NASA-ACROSS/across-server/commit/5490eae6e7f2c0b31d20f3b52fe9d702a1c38997))


### Bug Fixes

* **api:** stop across-tools custom types leaking into openapi.json ([#551](https://github.com/NASA-ACROSS/across-server/issues/551)) ([b9c5445](https://github.com/NASA-ACROSS/across-server/commit/b9c5445b9f3a7d8bdb672b8a7482a7ba9abfdefa))
* **schema:** remove across-tools coordinate from api router ([#536](https://github.com/NASA-ACROSS/across-server/issues/536)) ([80478b1](https://github.com/NASA-ACROSS/across-server/commit/80478b13c615a7680e504d789c4a9046c5187fce))
* set default page and page_limit for pagination ([#542](https://github.com/NASA-ACROSS/across-server/issues/542)) ([cb09ef9](https://github.com/NASA-ACROSS/across-server/commit/cb09ef9ca1c15b990e54e67631394cfbd71bdda8))
* update branch name to main ([cd9cbaa](https://github.com/NASA-ACROSS/across-server/commit/cd9cbaa884e005e4b546243dbbc7a40edd177011))
* update escpresso-feature-branch workflow back to main ([#586](https://github.com/NASA-ACROSS/across-server/issues/586)) ([cd9cbaa](https://github.com/NASA-ACROSS/across-server/commit/cd9cbaa884e005e4b546243dbbc7a40edd177011))

## [1.3.2](https://github.com/NASA-ACROSS/across-server/compare/v1.3.1...v1.3.2) (2026-03-25)


### Bug Fixes

* add migration to roll back daytime constraints ([#531](https://github.com/NASA-ACROSS/across-server/issues/531)) ([e7ee2f9](https://github.com/NASA-ACROSS/across-server/commit/e7ee2f9c83955feb7c4c41c9fa9617fc945a19bb))

## [1.3.1](https://github.com/NASA-ACROSS/across-server/compare/v1.3.0...v1.3.1) (2026-03-24)


### Bug Fixes

* **hotfix:** configure astropy to not download files ([#528](https://github.com/NASA-ACROSS/across-server/issues/528)) ([0f547eb](https://github.com/NASA-ACROSS/across-server/commit/0f547eb4a999e1d6317cb39614f116bda1e8e422))

## [1.3.0](https://github.com/NASA-ACROSS/across-server/compare/v1.2.0...v1.3.0) (2026-03-20)


### Features

* **data:** add daytime constraints for ground-based instruments ([#522](https://github.com/NASA-ACROSS/across-server/issues/522)) ([750da12](https://github.com/NASA-ACROSS/across-server/commit/750da12e581669c797e036f78eb84f38a48e430b))
* **login:** only send magic_link to webserver when running locally for development ([#494](https://github.com/NASA-ACROSS/across-server/issues/494)) ([00d0f15](https://github.com/NASA-ACROSS/across-server/commit/00d0f15b73bcca1bddbefc18f8677a05f9308672))
* **observation:** add footprints to observation table ([#489](https://github.com/NASA-ACROSS/across-server/issues/489)) ([0db8437](https://github.com/NASA-ACROSS/across-server/commit/0db84372b645a233ff0e461250920c5f347f4f74))
* **visibility:** add pointing constraint functionality to visibility service ([#498](https://github.com/NASA-ACROSS/across-server/issues/498)) ([54befed](https://github.com/NASA-ACROSS/across-server/commit/54befeda15b73d327c39df2fe4114f197f81c1bf))


### Bug Fixes

* **cicd:** use updated shared workflows to simplify cicd pipeline ([#519](https://github.com/NASA-ACROSS/across-server/issues/519)) ([4cd625b](https://github.com/NASA-ACROSS/across-server/commit/4cd625b428b908f6de79013df328ef300d19bdc3))
* convert timezone containing date strings to naive UTC datetimes ([#517](https://github.com/NASA-ACROSS/across-server/issues/517)) ([3267f2c](https://github.com/NASA-ACROSS/across-server/commit/3267f2c21bbd4edb996bc40600f8222e2c7672f4))
* **data:** add missing schedule cadences ([#512](https://github.com/NASA-ACROSS/across-server/issues/512)) ([3f35e6b](https://github.com/NASA-ACROSS/across-server/commit/3f35e6b2ccbe0f30593ed2c254fdf830b3cf4d14))
* **db:** fix multiple head revisions ([#521](https://github.com/NASA-ACROSS/across-server/issues/521)) ([210ad7c](https://github.com/NASA-ACROSS/across-server/commit/210ad7cadd33b879b3de40530d6b2ed9761bfee1))
* **db:** resolve drift of models to migrations ([#501](https://github.com/NASA-ACROSS/across-server/issues/501)) ([61657d5](https://github.com/NASA-ACROSS/across-server/commit/61657d5fce1c4dd55dc145859830b9f910de30ef))
* **deprecation:** update deprecated 422 constant ([#508](https://github.com/NASA-ACROSS/across-server/issues/508)) ([57c5ff7](https://github.com/NASA-ACROSS/across-server/commit/57c5ff7211295eaca6a583b191eaf9dc1b86dba0))
* hydrate null instrument values in /telescope endpoint ([b0404df](https://github.com/NASA-ACROSS/across-server/commit/b0404df717593349474e8541100d2136851d815e))
* **schedule:** fix indexing and identify duplicate schedules in bulk create ([#504](https://github.com/NASA-ACROSS/across-server/issues/504)) ([1b7abce](https://github.com/NASA-ACROSS/across-server/commit/1b7abce5ece6e5d9dd0092e49eab15e095fd748a))
* **telescope:** hydrate null instrument values in /telescope endpoint ([#524](https://github.com/NASA-ACROSS/across-server/issues/524)) ([b0404df](https://github.com/NASA-ACROSS/across-server/commit/b0404df717593349474e8541100d2136851d815e))
* **visibility:** add min_visibility_duration to joint visibility calculator ([#506](https://github.com/NASA-ACROSS/across-server/issues/506)) ([7784347](https://github.com/NASA-ACROSS/across-server/commit/778434736b2cf7e02549bc0306b32fb0137a0051))

## [1.2.0](https://github.com/NASA-ACROSS/across-server/compare/v1.1.0...v1.2.0) (2026-02-23)


### Features

* add ephemeris visibility type to LSSTCam ([#490](https://github.com/NASA-ACROSS/across-server/issues/490)) ([85af04d](https://github.com/NASA-ACROSS/across-server/commit/85af04d5af6e04047d90af931fdaf4996ae18b7e))
* add target name resolver ([#448](https://github.com/NASA-ACROSS/across-server/issues/448)) ([5f3c40e](https://github.com/NASA-ACROSS/across-server/commit/5f3c40e8cc2442d1d3c8cd1f7752afef23e4dd48))
* upgrading to across-tools==1.3.0 ([#495](https://github.com/NASA-ACROSS/across-server/issues/495)) ([749628e](https://github.com/NASA-ACROSS/across-server/commit/749628e66aca04a9e4ba4c22bf6dc5574703bc8a))
* **user:** soft delete user accounts ([#454](https://github.com/NASA-ACROSS/across-server/issues/454)) ([860fdfe](https://github.com/NASA-ACROSS/across-server/commit/860fdfe2b21a64f5907a28e1fd80a1b2af455497))


### Bug Fixes

* adding lsst schedule cadence ([#484](https://github.com/NASA-ACROSS/across-server/issues/484)) ([d3fc732](https://github.com/NASA-ACROSS/across-server/commit/d3fc732a0b1bfc759f86f4e892f86a61643a624f))
* **auth:** use correct return type for rotate key ([#438](https://github.com/NASA-ACROSS/across-server/issues/438)) ([553d924](https://github.com/NASA-ACROSS/across-server/commit/553d924f5e969bc70d929924d297041dfff61678))
* correct filter values calculated with bandwidths ([#470](https://github.com/NASA-ACROSS/across-server/issues/470)) ([ebe4613](https://github.com/NASA-ACROSS/across-server/commit/ebe461393b19860284592379a3edbdee69bed85f))
* **data:** change fermi lat observation types to slew ([#487](https://github.com/NASA-ACROSS/across-server/issues/487)) ([c49359a](https://github.com/NASA-ACROSS/across-server/commit/c49359a2b8ba55b640623c0004dc1fba2701f9ad))
* ra must be less than 360 ([b0a6e20](https://github.com/NASA-ACROSS/across-server/commit/b0a6e206fe46cb1093af4f243c314969cbcd0ed8))
* remove comment ([b0a6e20](https://github.com/NASA-ACROSS/across-server/commit/b0a6e206fe46cb1093af4f243c314969cbcd0ed8))
* undo change for depth_params ([b0a6e20](https://github.com/NASA-ACROSS/across-server/commit/b0a6e206fe46cb1093af4f243c314969cbcd0ed8))
* **validation:** don't error out on ra/dec = 0, validate range ([b0a6e20](https://github.com/NASA-ACROSS/across-server/commit/b0a6e206fe46cb1093af4f243c314969cbcd0ed8))
* **validation:** observations endpoint, don't error out on ra/dec = 0, validate range ([#462](https://github.com/NASA-ACROSS/across-server/issues/462)) ([b0a6e20](https://github.com/NASA-ACROSS/across-server/commit/b0a6e206fe46cb1093af4f243c314969cbcd0ed8))

## [1.1.0](https://github.com/NASA-ACROSS/across-server/compare/v1.0.0...v1.1.0) (2026-01-07)


### Features

* add apache 2.0 license ([#400](https://github.com/NASA-ACROSS/across-server/issues/400)) ([875716b](https://github.com/NASA-ACROSS/across-server/commit/875716b06af034a8e60ae9ed8d983bf6b35f9d9e))
* add favicon ([#393](https://github.com/NASA-ACROSS/across-server/issues/393)) ([b08a053](https://github.com/NASA-ACROSS/across-server/commit/b08a0536a5323f385b63ca8e4373f2aeb8994ec7))
* add joint visibility calculator endpoint ([#398](https://github.com/NASA-ACROSS/across-server/issues/398)) ([ae4e2d8](https://github.com/NASA-ACROSS/across-server/commit/ae4e2d843692dcf99b08ea8c71896ada4144d3af))
* add SAA constraints ([#376](https://github.com/NASA-ACROSS/across-server/issues/376)) ([933290d](https://github.com/NASA-ACROSS/across-server/commit/933290d923d13d7b231119dbe6ea9db91c42643a))
* **legal:** add NASA copyright notices ([#402](https://github.com/NASA-ACROSS/across-server/issues/402)) ([af4a8d8](https://github.com/NASA-ACROSS/across-server/commit/af4a8d80fbc7c45b2b816134f821a8ae7a4a03f1))
* rubin observatory migration ([#394](https://github.com/NASA-ACROSS/across-server/issues/394)) ([64c3b29](https://github.com/NASA-ACROSS/across-server/commit/64c3b29bc93899b357c2643cc1faee65be38d9e4))
* **schedule:** performance improvements, store observation_count on schedule table ([#391](https://github.com/NASA-ACROSS/across-server/issues/391)) ([fe79761](https://github.com/NASA-ACROSS/across-server/commit/fe7976119c13e04e46034b7e292b66385cb6cd62))


### Bug Fixes

* add debug logs for rotate key ([#435](https://github.com/NASA-ACROSS/across-server/issues/435)) ([a0a19eb](https://github.com/NASA-ACROSS/across-server/commit/a0a19ebda55c0f45fbd19e0aca5a964ef2ca44da))
* adding observation_count to seeded schedule ([#397](https://github.com/NASA-ACROSS/across-server/issues/397)) ([f9dae2d](https://github.com/NASA-ACROSS/across-server/commit/f9dae2d3a8a525ed924278f496a4ac025608ff58))
* **cicd:** remove ssh-private-key req ([#436](https://github.com/NASA-ACROSS/across-server/issues/436)) ([ac9070b](https://github.com/NASA-ACROSS/across-server/commit/ac9070b24e01c0086194cc460716bffc27724b66))
* **cicd:** use shared workflows and actions ([#427](https://github.com/NASA-ACROSS/across-server/issues/427)) ([19e15fd](https://github.com/NASA-ACROSS/across-server/commit/19e15fd1ae47f569e9a525067c836eb87859dde5))
* daterange begin and end fix for observations ([1caf420](https://github.com/NASA-ACROSS/across-server/commit/1caf4203ede79c8d9ebd7a82be821eb1f9d2efa5))
* **observation:** correct date-range filtering logic ([#434](https://github.com/NASA-ACROSS/across-server/issues/434)) ([1caf420](https://github.com/NASA-ACROSS/across-server/commit/1caf4203ede79c8d9ebd7a82be821eb1f9d2efa5))
* **org-name:** update organization name ([#404](https://github.com/NASA-ACROSS/across-server/issues/404)) ([48195c9](https://github.com/NASA-ACROSS/across-server/commit/48195c98fa51b95e4bf31efb44b4866412832196))
* use across pypi deps ([#426](https://github.com/NASA-ACROSS/across-server/issues/426)) ([ac02ba5](https://github.com/NASA-ACROSS/across-server/commit/ac02ba5301ffd990f6abd41f0ef807cb773521bf))


### Documentation

* **cicd:** document general cicd flow ([#389](https://github.com/NASA-ACROSS/across-server/issues/389)) ([6e5a14e](https://github.com/NASA-ACROSS/across-server/commit/6e5a14e78862572730254682f2083a038845c2f2))

## [1.0.0](https://github.com/NASA-ACROSS/across-server/compare/v0.4.2...v1.0.0) (2025-10-27)


### ⚠ BREAKING CHANGES

* release for v1 ([#385](https://github.com/NASA-ACROSS/across-server/issues/385))
* v1 release ([#386](https://github.com/NASA-ACROSS/across-server/issues/386))

### Features

* additional description for visibility calculator route in api docs ([#383](https://github.com/NASA-ACROSS/across-server/issues/383)) ([bfec41c](https://github.com/NASA-ACROSS/across-server/commit/bfec41c84d4d6d8f666a93ac94189dadc689a255))
* release for v1 ([#385](https://github.com/NASA-ACROSS/across-server/issues/385)) ([c5f54fb](https://github.com/NASA-ACROSS/across-server/commit/c5f54fbd1fac3dd0b8db4a5c61fde3b188522aa7))
* release for v1 ([#385](https://github.com/NASA-ACROSS/across-server/issues/385)) ([ac901ce](https://github.com/NASA-ACROSS/across-server/commit/ac901ce97a3272c6fe8714292c9dcc485bcb5883))
* update constraints for Swift instruments ([#381](https://github.com/NASA-ACROSS/across-server/issues/381)) ([99878b2](https://github.com/NASA-ACROSS/across-server/commit/99878b2859494ba0c85abeda0227754672cdf559))
* v1 release ([#386](https://github.com/NASA-ACROSS/across-server/issues/386)) ([c5f54fb](https://github.com/NASA-ACROSS/across-server/commit/c5f54fbd1fac3dd0b8db4a5c61fde3b188522aa7))

## [0.4.2](https://github.com/NASA-ACROSS/across-server/compare/v0.4.1...v0.4.2) (2025-10-22)


### Bug Fixes

* **release:** push to core-server ecr ([3a93c9f](https://github.com/NASA-ACROSS/across-server/commit/3a93c9f13a7f7e0216aeda3003fe724c7316477a))

## [0.4.1](https://github.com/NASA-ACROSS/across-server/compare/v0.4.0...v0.4.1) (2025-10-22)


### Bug Fixes

* **release:** release-merge needs ci as dep before publishing ([#377](https://github.com/NASA-ACROSS/across-server/issues/377)) ([c76e494](https://github.com/NASA-ACROSS/across-server/commit/c76e494b3c8240f9209f4da406c51bc51b817935))

## [0.4.0](https://github.com/NASA-ACROSS/across-server/compare/v0.3.2...v0.4.0) (2025-10-22)


### Features

* add Keck observatory data migration ([#371](https://github.com/NASA-ACROSS/across-server/issues/371)) ([2bd8551](https://github.com/NASA-ACROSS/across-server/commit/2bd85516534a4d50dbca88d1bf66c80188d55eb7))
* **cron:** add schedule_cadence table and populate with ingestion cron timings ([#342](https://github.com/NASA-ACROSS/across-server/issues/342)) ([8b6e1d4](https://github.com/NASA-ACROSS/across-server/commit/8b6e1d4443c13cb6946d34cc2a9ee3de4ebf8435))
* **tools:** add single instrument visibility endpoint ([#344](https://github.com/NASA-ACROSS/across-server/issues/344)) ([f21db18](https://github.com/NASA-ACROSS/across-server/commit/f21db184f491eee7317602683530e1b6c5212e52))


### Bug Fixes

* add self_access authorization strategy to delete user route ([#359](https://github.com/NASA-ACROSS/across-server/issues/359)) ([069fac5](https://github.com/NASA-ACROSS/across-server/commit/069fac528579ae2e4a99b99ca0fb84d70c5b35d6))
* add title, summary, and description to v1 docs swagger ui ([#362](https://github.com/NASA-ACROSS/across-server/issues/362)) ([1499c4b](https://github.com/NASA-ACROSS/across-server/commit/1499c4bbc65dcccc4363d0e925cf034ebcf6a952))
* deployed api docs URL matches currently deployed environment ([#356](https://github.com/NASA-ACROSS/across-server/issues/356)) ([41699d3](https://github.com/NASA-ACROSS/across-server/commit/41699d3f900e471984c90cea5f0647818f079349))
* deployed docs URL matches currently deployed environment ([41699d3](https://github.com/NASA-ACROSS/across-server/commit/41699d3f900e471984c90cea5f0647818f079349))
* **deploy:** merge release pr triggers release-please action ([#360](https://github.com/NASA-ACROSS/across-server/issues/360)) ([e3b9af2](https://github.com/NASA-ACROSS/across-server/commit/e3b9af24a5e24c3d918d401521c65ff64049a7a7))
* **deploy:** prevent main from running on release pr merge ([ff92ce7](https://github.com/NASA-ACROSS/across-server/commit/ff92ce72eb4a4d96947c493daf25f72f065f155a))
* **migrations:** adding migration for jwst ephmeris type to jpl ([08d1c42](https://github.com/NASA-ACROSS/across-server/commit/08d1c42ad60a6ae93257aa6f55af129511cb4b46))
* **migrations:** adding migration for jwst ephmeris type to jpl ([#370](https://github.com/NASA-ACROSS/across-server/issues/370)) ([08d1c42](https://github.com/NASA-ACROSS/across-server/commit/08d1c42ad60a6ae93257aa6f55af129511cb4b46))
* nested user service account schema in group role schema causing validation error ([#368](https://github.com/NASA-ACROSS/across-server/issues/368)) ([ebb9cdd](https://github.com/NASA-ACROSS/across-server/commit/ebb9cdd768791677ad1ee4bf6c9685b22b2202eb))
* remove unlabeled trigger from feature branch CI workflow ([#366](https://github.com/NASA-ACROSS/across-server/issues/366)) ([c1a19fe](https://github.com/NASA-ACROSS/across-server/commit/c1a19fe983dce265a241183aafe8d1e02533aa5c))
* **schedule:** sort by created_on DESC ([#353](https://github.com/NASA-ACROSS/across-server/issues/353)) ([e1d8d2d](https://github.com/NASA-ACROSS/across-server/commit/e1d8d2d3037696458e349a2d5bdc688a10b0a3e6))
* set local_only_route decorator for debugging routes ([#364](https://github.com/NASA-ACROSS/across-server/issues/364)) ([b131663](https://github.com/NASA-ACROSS/across-server/commit/b131663a8a905d817cdae7f432fdb20ff6a62962))
* **tle:** add system permission to enable system role to write TLE ([#355](https://github.com/NASA-ACROSS/across-server/issues/355)) ([bae350c](https://github.com/NASA-ACROSS/across-server/commit/bae350ca02eb2d7be37606b8778f00ce361bd9a1))
* **visibility:** raise appropriate exception if ephemeris calculations fail ([#375](https://github.com/NASA-ACROSS/across-server/issues/375)) ([c1360e0](https://github.com/NASA-ACROSS/across-server/commit/c1360e08ed579ff31126b8341875dc6c72039797))

## [0.3.2](https://github.com/NASA-ACROSS/across-server/compare/v0.3.1...v0.3.2) (2025-09-16)


### Bug Fixes

* **deploy:** overrides for staging and prod migration ([#349](https://github.com/NASA-ACROSS/across-server/issues/349)) ([d0a1edd](https://github.com/NASA-ACROSS/across-server/commit/d0a1edd8b717c77ab74cf8cb8a2c09465aacbe9b))

## [0.3.1](https://github.com/NASA-ACROSS/across-server/compare/v0.3.0...v0.3.1) (2025-09-16)


### Bug Fixes

* **deploy:** add missing comma ([0b56ef0](https://github.com/NASA-ACROSS/across-server/commit/0b56ef0859a52f284ea3c9e6eaab420ce33b58b5))
* **deploy:** env var values must be strings ([#345](https://github.com/NASA-ACROSS/across-server/issues/345)) ([04c5275](https://github.com/NASA-ACROSS/across-server/commit/04c527523e1041abd2dfc3c0bfe473ee7e16ef0a))
* **deploy:** set ci db user for migrations ([#347](https://github.com/NASA-ACROSS/across-server/issues/347)) ([792eaaa](https://github.com/NASA-ACROSS/across-server/commit/792eaaa214928b984529978d976dab8ae22064ae))
* **deploy:** set containerOverrides to include the env overrides ([#346](https://github.com/NASA-ACROSS/across-server/issues/346)) ([f12acc9](https://github.com/NASA-ACROSS/across-server/commit/f12acc9ee087750c65f73c4a068f3f853fd9174d))

## [0.3.0](https://github.com/NASA-ACROSS/across-server/compare/v0.2.1...v0.3.0) (2025-07-24)


### Features

* add Hubble observatory data migration ([#283](https://github.com/NASA-ACROSS/across-server/issues/283)) ([6a22bf6](https://github.com/NASA-ACROSS/across-server/commit/6a22bf625705bd053067ac0e0873ab76b19e4fd9))
* **api:** add interface for instrument Filter ([#285](https://github.com/NASA-ACROSS/across-server/issues/285)) ([ea1f815](https://github.com/NASA-ACROSS/across-server/commit/ea1f815b1da9f9f6de36eb08c8e744045e612621))

## [0.2.1](https://github.com/NASA-ACROSS/across-server/compare/v0.2.0...v0.2.1) (2025-07-21)


### Bug Fixes

* add missing backslash command for migrate ([#307](https://github.com/NASA-ACROSS/across-server/issues/307)) ([b6e9edc](https://github.com/NASA-ACROSS/across-server/commit/b6e9edc02425dc2cfdf44902b1c4ab7399bd3f9c))
* add return type ([#309](https://github.com/NASA-ACROSS/across-server/issues/309)) ([be251be](https://github.com/NASA-ACROSS/across-server/commit/be251be2682254e7130dd59201d19c4104cb618e))
* **docs:** display build version on subapps ([#305](https://github.com/NASA-ACROSS/across-server/issues/305)) ([b270a68](https://github.com/NASA-ACROSS/across-server/commit/b270a68ff5b58127dab8c4f1bfc3ea4b1a7c4b38))

## [0.2.0](https://github.com/NASA-ACROSS/across-server/compare/v0.1.1...v0.2.0) (2025-07-18)


### Features

* **lint:** add commitlint on PR titles ([#299](https://github.com/NASA-ACROSS/across-server/issues/299)) ([9768191](https://github.com/NASA-ACROSS/across-server/commit/976819146d2aba9fc74d45eaeb86db5538aef76f))


### Bug Fixes

* **deploy:** increase timeout to 30m ([ffa8311](https://github.com/NASA-ACROSS/across-server/commit/ffa83118d70578d1c52f624335c0550574c0b81a))
* do not cancel in progress for lint, it doesn't restart ([50c3e2b](https://github.com/NASA-ACROSS/across-server/commit/50c3e2b27e7d08c864744ab3dbbf0d64262a36ce))
* **gha:** proper glob matching for feature workflow trigger ([08dfe78](https://github.com/NASA-ACROSS/across-server/commit/08dfe78bd3cd4b085d1ae434f882d375841e508d))
* increase deploymnet timeout ([fc37748](https://github.com/NASA-ACROSS/across-server/commit/fc3774855e1f609784a15d96a352132bed8f3a73))

## [0.1.1](https://github.com/NASA-ACROSS/across-server/compare/v0.1.0...v0.1.1) (2025-07-18)


### Bug Fixes

* **release:** run release-pr on push to main ([#300](https://github.com/NASA-ACROSS/across-server/issues/300)) ([e8c5295](https://github.com/NASA-ACROSS/across-server/commit/e8c529553c51c1efebaaceea3452d7d8574f4a56))

## 0.1.0 (2025-07-17)


### ⚠ BREAKING CHANGES

* delete create role route ([#288](https://github.com/NASA-ACROSS/across-server/issues/288))
* create role route is deleted

### Features

* add `release-please` and `release` gh workflows to deploy staging and prod ([#290](https://github.com/NASA-ACROSS/across-server/issues/290)) ([0791415](https://github.com/NASA-ACROSS/across-server/commit/07914152541ba8b2f2a93c3513699be658f43b10))
* add Chandra data migration ([#262](https://github.com/NASA-ACROSS/across-server/issues/262)) ([aeadbdb](https://github.com/NASA-ACROSS/across-server/commit/aeadbdb00a333c5ae5daa036e484b24d28816aa7))
* add development commands and an ask 'fn' ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* add email functionality to user creation and login ([#64](https://github.com/NASA-ACROSS/across-server/issues/64)) ([898dcf8](https://github.com/NASA-ACROSS/across-server/commit/898dcf82147c06460eb05617d6ea4b6ce9693297))
* add help command to Makefile ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* Add nicer data migration ([#259](https://github.com/NASA-ACROSS/across-server/issues/259)) ([e812532](https://github.com/NASA-ACROSS/across-server/commit/e812532825041ba56c7b3f687f13a63ca79a6901))
* add nustar observatory migration ([#245](https://github.com/NASA-ACROSS/across-server/issues/245)) ([66db486](https://github.com/NASA-ACROSS/across-server/commit/66db48613368e02f397b91adb69572bc2b3ccfb6))
* add observatory/telescope/instrument metadata parameters ([#199](https://github.com/NASA-ACROSS/across-server/issues/199)) ([d570c6d](https://github.com/NASA-ACROSS/across-server/commit/d570c6d1bace454c56aacb99a4be7a6aaa6e2c64))
* add post observation endpoint ([#16](https://github.com/NASA-ACROSS/across-server/issues/16)) ([b1cdf9c](https://github.com/NASA-ACROSS/across-server/commit/b1cdf9c1badfb4142de85e0ca2295e9bd2f0b129))
* add Swift observatory data ([#265](https://github.com/NASA-ACROSS/across-server/issues/265)) ([c98efdc](https://github.com/NASA-ACROSS/across-server/commit/c98efdccb8f8c99c70a214ab49adc8094f95860f))
* **api:** use subapps for versioning ([a75412e](https://github.com/NASA-ACROSS/across-server/commit/a75412ec87f959b9e3a033139743d3e6c3bb4558))
* **auth:** add client_credentials auth flow for service account access ([#246](https://github.com/NASA-ACROSS/across-server/issues/246)) ([56055d9](https://github.com/NASA-ACROSS/across-server/commit/56055d981225c67cefc6bdf51db1bbbf23fd17e6))
* **build:** Alter `make lock` so it rebuilds lock files for all environments ([#84](https://github.com/NASA-ACROSS/across-server/issues/84)) ([f9b4830](https://github.com/NASA-ACROSS/across-server/commit/f9b4830200c1f07a356bbccb271405c0fbbe942c))
* change pixi for Makefile and uv for dep management. Adjust Dockerfile as needed for usage. ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* change pixi for Makefile and uv for dep mgmt. Adjust Dockerfile as needed for usage. ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* **cicd:** add deployment GHA workflows for feature branch ([#244](https://github.com/NASA-ACROSS/across-server/issues/244)) ([670976b](https://github.com/NASA-ACROSS/across-server/commit/670976b3e78b36eb2f7a1a1be806dd41fa8cc243))
* convert `pixi` to `uv` with the usage of a Makefile for project commands ([#10](https://github.com/NASA-ACROSS/across-server/issues/10)) ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* **db:** add ability to connect to AWS aurora cluster ([#207](https://github.com/NASA-ACROSS/across-server/issues/207)) ([d2c2c52](https://github.com/NASA-ACROSS/across-server/commit/d2c2c52e19c59499d5c0736628ce2af90b2dce59))
* **db:** convert necessary seeds into migrations for deployment ([#227](https://github.com/NASA-ACROSS/across-server/issues/227)) ([f85af64](https://github.com/NASA-ACROSS/across-server/commit/f85af642ae34327ab6febb8896c0c33e0c7df749))
* **docker:** buildable server image tagged by SHA by default, add TYPE_CHECKING check ([#224](https://github.com/NASA-ACROSS/across-server/issues/224)) ([3812982](https://github.com/NASA-ACROSS/across-server/commit/381298259a39ab85c4e19a50e1c3dd039f28c75c))
* GET endpoints for Observatory, Telescope, and Instrument ([#138](https://github.com/NASA-ACROSS/across-server/issues/138)) ([e09ae77](https://github.com/NASA-ACROSS/across-server/commit/e09ae77db93ad00639d33823bc9e1474bb69d0c2))
* **group_role:** add group role crud and assign/remove role to user management system ([#186](https://github.com/NASA-ACROSS/across-server/issues/186)) ([dd4dd73](https://github.com/NASA-ACROSS/across-server/commit/dd4dd737f394704f4f9207a8ac51bdf833a845c9))
* init design and structure of server ([#1](https://github.com/NASA-ACROSS/across-server/issues/1)) ([de9c4bd](https://github.com/NASA-ACROSS/across-server/commit/de9c4bd5b461c0a77e3b7a3a445228b76af9850a))
* **invite:** add user invitation and removal to user group management system ([#208](https://github.com/NASA-ACROSS/across-server/issues/208)) ([2ae0ebc](https://github.com/NASA-ACROSS/across-server/commit/2ae0ebce2b11799f3a81156cc99407602a15262b))
* **limiter:** add rate limiting with conditional limits ([#261](https://github.com/NASA-ACROSS/across-server/issues/261)) ([c84baa1](https://github.com/NASA-ACROSS/across-server/commit/c84baa19640679034a711050deadef105f89d4f4))
* **logging:** add `structlog`, correlation IDs, and custom logging middleware ([#137](https://github.com/NASA-ACROSS/across-server/issues/137)) ([3877bdc](https://github.com/NASA-ACROSS/across-server/commit/3877bdca06ad947521c1ae5dfdcb14456fe439fd))
* main deploy to dev ([#276](https://github.com/NASA-ACROSS/across-server/issues/276)) ([ab67a11](https://github.com/NASA-ACROSS/across-server/commit/ab67a11071dcaf4c20b115a6d9d0ea384224b5d6))
* **migration:** observatory migration for ixpe ([#212](https://github.com/NASA-ACROSS/across-server/issues/212)) ([1f679f0](https://github.com/NASA-ACROSS/across-server/commit/1f679f0404a0cd10e1a8def3827ed638f78beec7))
* **migrations:** add functions to build ssa records and delete, to avoid duplicative code ([4bd3dcc](https://github.com/NASA-ACROSS/across-server/commit/4bd3dcc6ad24e51597407dd118a25612a9ce0c1c))
* mv docker files to containers dir, fix missing check for uv ([afcea4b](https://github.com/NASA-ACROSS/across-server/commit/afcea4ba2ac7b88c401e5a40ea1e297454241de1))
* **observation:** GET and GET Many ([#228](https://github.com/NASA-ACROSS/across-server/issues/228)) ([e4177fa](https://github.com/NASA-ACROSS/across-server/commit/e4177fa390f3154b5e092bb29b7fc43c63828600))
* **observatory:** Add ephemeris type and ephemeris parameters to `/observatory` endpoint ([#190](https://github.com/NASA-ACROSS/across-server/issues/190)) ([1ca62fa](https://github.com/NASA-ACROSS/across-server/commit/1ca62faf875a78ab30cc47f118581fb4b3c7ba32))
* **pagination:** add pagination filtering parameters to schedule routes ([#253](https://github.com/NASA-ACROSS/across-server/issues/253)) ([1897b52](https://github.com/NASA-ACROSS/across-server/commit/1897b52966cf489823a05fe1e125cd4d42702d94))
* **role:** create user service_account group_role router and service ([#134](https://github.com/NASA-ACROSS/across-server/issues/134)) ([fab2b49](https://github.com/NASA-ACROSS/across-server/commit/fab2b49c1e00bff25799f9b380c3f8da39b7c3a2))
* schedule API ([#105](https://github.com/NASA-ACROSS/across-server/issues/105)) ([c3030ae](https://github.com/NASA-ACROSS/across-server/commit/c3030ae755c4f8eb677e534a4f45a2194fa8aafb))
* Schedule API (get, post) ([c3030ae](https://github.com/NASA-ACROSS/across-server/commit/c3030ae755c4f8eb677e534a4f45a2194fa8aafb))
* **schedule:** add bulk schedule create ([#258](https://github.com/NASA-ACROSS/across-server/issues/258)) ([4198894](https://github.com/NASA-ACROSS/across-server/commit/41988947c920485f39cdf23a249834495a8f58e2))
* **server:** Add FOV type for instruments, and validate schedules and observations for instruments ([#220](https://github.com/NASA-ACROSS/across-server/issues/220)) ([273b34f](https://github.com/NASA-ACROSS/across-server/commit/273b34f4d834c7da37b9e12449368179479ae189))
* **server:** Add service account models and API ([#59](https://github.com/NASA-ACROSS/across-server/issues/59)) ([3aa25fb](https://github.com/NASA-ACROSS/across-server/commit/3aa25fb42a6406d9b73facb2095c50c1ccf5f0b3))
* **slew:** support slew surveys for observation type enum ([#268](https://github.com/NASA-ACROSS/across-server/issues/268)) ([7243f8e](https://github.com/NASA-ACROSS/across-server/commit/7243f8e18735e9815159409df67d945f3d9f62d5))
* **tle:** Create TLE Service with POST endpoint ([#88](https://github.com/NASA-ACROSS/across-server/issues/88)) ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))


### Bug Fixes

* Allow User to do from_attributes ([42af211](https://github.com/NASA-ACROSS/across-server/commit/42af211ddd0378e6a6890d6b704f15cfe670f16c))
* **api:** Remove /observation endpoint as it's not used and incorrectly defined ([#193](https://github.com/NASA-ACROSS/across-server/issues/193)) ([be9c8eb](https://github.com/NASA-ACROSS/across-server/commit/be9c8ebdbcd5d89f42cd810388d50352464ee5e5))
* **api:** Remove /observation endpoint as it's not used and incorrectly defined. ([be9c8eb](https://github.com/NASA-ACROSS/across-server/commit/be9c8ebdbcd5d89f42cd810388d50352464ee5e5))
* **auth:** Fix crash in /auth/login, send HTTP exception instead ([4ac0e4f](https://github.com/NASA-ACROSS/across-server/commit/4ac0e4ffcccbb8817629f13c5c1998384863e3ec))
* **auth:** Fix crash in `/auth/login`, send HTTP exception instead ([#275](https://github.com/NASA-ACROSS/across-server/issues/275)) ([4ac0e4f](https://github.com/NASA-ACROSS/across-server/commit/4ac0e4ffcccbb8817629f13c5c1998384863e3ec))
* **build:** Fix `mypy` path in Makefile ([#49](https://github.com/NASA-ACROSS/across-server/issues/49)) ([169a764](https://github.com/NASA-ACROSS/across-server/commit/169a764bc9c7e2d0559ff38f3beee256a8a90c60))
* **build:** Remove option that was causing `make build` to fail ([#240](https://github.com/NASA-ACROSS/across-server/issues/240)) ([0527e8f](https://github.com/NASA-ACROSS/across-server/commit/0527e8f2881ad1ff804412e2214af716c096cc37))
* **build:** Remove option that was making make build fail ([0527e8f](https://github.com/NASA-ACROSS/across-server/commit/0527e8f2881ad1ff804412e2214af716c096cc37))
* **build:** Unpin dependencies to allow dependabot to fix security issues ([#87](https://github.com/NASA-ACROSS/across-server/issues/87)) ([5929445](https://github.com/NASA-ACROSS/across-server/commit/59294451d9d94c247328f34e3ca0c60c62bd8309))
* **build:** Unpin dependencies, particularly fastapi to allow dependabot to fix a high security alert on starlette ([5929445](https://github.com/NASA-ACROSS/across-server/commit/59294451d9d94c247328f34e3ca0c60c62bd8309))
* Correct return types for `/user/{user_id}/service-account/{service_account_id}/group-role` endpoint ([#173](https://github.com/NASA-ACROSS/across-server/issues/173)) ([2cec458](https://github.com/NASA-ACROSS/across-server/commit/2cec458e95084796502c24226164ae7ddf6770e8))
* **db:** add pre ping parameter to db async engine to resolve database connection reset errors ([#203](https://github.com/NASA-ACROSS/across-server/issues/203)) ([9a46f6b](https://github.com/NASA-ACROSS/across-server/commit/9a46f6bab6e235fd18ce0fc4edf67e8e8997ce30))
* **db:** migrations missing schema, revision heads adjusted, init filename will be first ([#214](https://github.com/NASA-ACROSS/across-server/issues/214)) ([857ab86](https://github.com/NASA-ACROSS/across-server/commit/857ab863b3148a7e1d44af4899dd96e1de08c2dd))
* **db:** new migrations new check appropriate schemas ([#217](https://github.com/NASA-ACROSS/across-server/issues/217)) ([d972886](https://github.com/NASA-ACROSS/across-server/commit/d9728866867ea5e1e143526c206aa2ebd746f7e8))
* **db:** UTC time not enforced in database `created_on` and `modified_on` ([#126](https://github.com/NASA-ACROSS/across-server/issues/126)) ([fc09979](https://github.com/NASA-ACROSS/across-server/commit/fc0997933b34f272c945bb81070285338f63703d))
* **env:** update env var names and values to fix sending emails ([#218](https://github.com/NASA-ACROSS/across-server/issues/218)) ([1267af1](https://github.com/NASA-ACROSS/across-server/commit/1267af1f876c373b7a35954e8d1b92375d0c8ed0))
* **exception:** Clarify exception for TLE not found ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **group-role:** add  to prefix, remove unused code ([c13bed6](https://github.com/NASA-ACROSS/across-server/commit/c13bed6f9be679afd755a22ae11ac2b7ed22c9ed))
* **group-role:** add `group` to prefix, remove unused code ([#101](https://github.com/NASA-ACROSS/across-server/issues/101)) ([c13bed6](https://github.com/NASA-ACROSS/across-server/commit/c13bed6f9be679afd755a22ae11ac2b7ed22c9ed))
* **group:** add read groups permission ([#102](https://github.com/NASA-ACROSS/across-server/issues/102)) ([d97e2fa](https://github.com/NASA-ACROSS/across-server/commit/d97e2faddf708de100a05f9caf9eea4de34b93cf))
* **hard_reset:** add ssh default and platform linux/amd64 to docker-compose.local ([#230](https://github.com/NASA-ACROSS/across-server/issues/230)) ([9974e1c](https://github.com/NASA-ACROSS/across-server/commit/9974e1ce475faacfd5bacf33a757187ee29e63ea))
* **hard_reset:** add ssh default and platform linux/amd64 to docker-compose.local and remove docker-compose.prod because it is not used ([9974e1c](https://github.com/NASA-ACROSS/across-server/commit/9974e1ce475faacfd5bacf33a757187ee29e63ea))
* **instrument:** Fix instrument search based on telescope ID or name ([#252](https://github.com/NASA-ACROSS/across-server/issues/252)) ([f4837c5](https://github.com/NASA-ACROSS/across-server/commit/f4837c54cdd51e6fe826ba9054b1161e9688dc93))
* **lint:** Change `make lint` to lint all files. ([#159](https://github.com/NASA-ACROSS/across-server/issues/159)) ([030f877](https://github.com/NASA-ACROSS/across-server/commit/030f8779d8a8395ed0009ce1a7d4243b948a3c76))
* **migration:** Added missing primary_key definitions to TLE migration ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **migration:** Edit the create TESS migration so that it adds group admin role ([#233](https://github.com/NASA-ACROSS/across-server/issues/233)) ([3499d2e](https://github.com/NASA-ACROSS/across-server/commit/3499d2e3c53cb81847ee1df8167eac657670f257))
* **migrations:** Hotfix for make reset ([#162](https://github.com/NASA-ACROSS/across-server/issues/162)) ([84ef2ab](https://github.com/NASA-ACROSS/across-server/commit/84ef2abdb0e235372d050d2c0c5f6c66ded44e3b))
* **python:** Update code to be uniformly Python 3.12 compliant ([#129](https://github.com/NASA-ACROSS/across-server/issues/129)) ([f692e02](https://github.com/NASA-ACROSS/across-server/commit/f692e02a96b3367481ad83f5e7e0b99a39ab9cb9))
* **release:** add missing token inputs ([0abce02](https://github.com/NASA-ACROSS/across-server/commit/0abce02c1fcf281c458f297514d63352d62a6b03))
* Remove inadvertant code commit ([42af211](https://github.com/NASA-ACROSS/across-server/commit/42af211ddd0378e6a6890d6b704f15cfe670f16c))
* remove logging middleware in mounted app to prevent dupe logs ([#267](https://github.com/NASA-ACROSS/across-server/issues/267)) ([094fb40](https://github.com/NASA-ACROSS/across-server/commit/094fb403926aebef20e15e7fd2d50b47401b3469))
* **test:** Add test for schemas.TLE conversion of epoch to datetime. Fixes. ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **tests:** fix hanging email service test ([#136](https://github.com/NASA-ACROSS/across-server/issues/136)) ([6cbd979](https://github.com/NASA-ACROSS/across-server/commit/6cbd979d930e46399eae19f5a71b058071bcb1b3))
* **tests:** Move `mock_global_access` and `mock_self_access` to top level `conftest.py` ([#98](https://github.com/NASA-ACROSS/across-server/issues/98)) ([c6c1283](https://github.com/NASA-ACROSS/across-server/commit/c6c1283010cace7a430c614710bb2b7260f1976b))
* **tests:** Move mock_global_access and mock_self_access to top level conftest.py ([c6c1283](https://github.com/NASA-ACROSS/across-server/commit/c6c1283010cace7a430c614710bb2b7260f1976b))
* **tests:** Move things into conftest.py ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **tle:** Fix exists logic ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **tle:** Remove id from TLE model, as it means norad_id + epoch no longer are a unique entry ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **tle:** When TLE is not found return None (as per tech spec) ([d2d97ee](https://github.com/NASA-ACROSS/across-server/commit/d2d97eed473a20af1b051da3fa9922c8ef5327d5))
* **type:** Require typed functions/methods in mypy. Add pydantic plugin. ([#148](https://github.com/NASA-ACROSS/across-server/issues/148)) ([ea33124](https://github.com/NASA-ACROSS/across-server/commit/ea331249a01e0ec8ab616c0657f496de22f595a4))
* **types:** Add missing type decoration to entire repo ([#167](https://github.com/NASA-ACROSS/across-server/issues/167)) ([ada6987](https://github.com/NASA-ACROSS/across-server/commit/ada69872d59ec25ab1d48acf474d7987d94a36c3))
* **types:** Correct returns to be Pydantic instead of SQLA ([4af3cae](https://github.com/NASA-ACROSS/across-server/commit/4af3caeff4747303a7d7bf12cfecbd9d26f0e259))
* **types:** Fix /role endpoints to return Pydantic Schema, not SQLA Models ([#163](https://github.com/NASA-ACROSS/across-server/issues/163)) ([42af211](https://github.com/NASA-ACROSS/across-server/commit/42af211ddd0378e6a6890d6b704f15cfe670f16c))
* **types:** Fix return types for /group endpoints to Pydantic schema ([#169](https://github.com/NASA-ACROSS/across-server/issues/169)) ([26b6eff](https://github.com/NASA-ACROSS/across-server/commit/26b6eff5d02a5c119ff99eb365f29444e7191043))
* **types:** For `/user/{user_id}/service_account` endpoints, correct returns to be Pydantic instead of SQLA ([#165](https://github.com/NASA-ACROSS/across-server/issues/165)) ([4af3cae](https://github.com/NASA-ACROSS/across-server/commit/4af3caeff4747303a7d7bf12cfecbd9d26f0e259))
* **types:** Return pydantic schema for /user endpoints ([#164](https://github.com/NASA-ACROSS/across-server/issues/164)) ([9dd15e9](https://github.com/NASA-ACROSS/across-server/commit/9dd15e9c03f3ee0f2f409a8d3a9373642b2c0850))
* **typing:** Fix typing of `Telescope` model `observatory_id` attribute ([#156](https://github.com/NASA-ACROSS/across-server/issues/156)) ([4092714](https://github.com/NASA-ACROSS/across-server/commit/4092714294ba6c581c0ab996cd857f0c44f86778))
* **typing:** Remove last `Optional`s. Fix use of Optional where default is not `None`. ([#145](https://github.com/NASA-ACROSS/across-server/issues/145)) ([f0c43b1](https://github.com/NASA-ACROSS/across-server/commit/f0c43b1b84cb0cfcc313a36b5dc671c07f524d88))
* Update all `from_orm` constructors to be class methods ([#238](https://github.com/NASA-ACROSS/across-server/issues/238)) ([919b17e](https://github.com/NASA-ACROSS/across-server/commit/919b17e8c4c409fdfe3fccc2cb0c24e8d26cb411))
* updating a user without all fields present ([#38](https://github.com/NASA-ACROSS/across-server/issues/38)) ([ef82f96](https://github.com/NASA-ACROSS/across-server/commit/ef82f96c0fe4d91429d939dc801d39142d9b1360))
* Use BaseSchema instead of BaseModel ([42af211](https://github.com/NASA-ACROSS/across-server/commit/42af211ddd0378e6a6890d6b704f15cfe670f16c))
* **user:** add character restrictions to string inputs ([#112](https://github.com/NASA-ACROSS/across-server/issues/112)) ([0b0182f](https://github.com/NASA-ACROSS/across-server/commit/0b0182f7d53db1912a6901f08ccb116db420a478))


### Documentation

* adjust issue templates to follow yaml syntax ([8b2e810](https://github.com/NASA-ACROSS/across-server/commit/8b2e8105748a1f6e43c51aa252ac73b8fea333a2))
* adjust ticket template to include more granular sections ([65e39d1](https://github.com/NASA-ACROSS/across-server/commit/65e39d14d949a852b02fb77f31ceaec2d7193096))


### Miscellaneous Chores

* delete create role route ([e7a7a33](https://github.com/NASA-ACROSS/across-server/commit/e7a7a33b734425294a916793f391fbf3aca112cd))
* delete create role route ([#288](https://github.com/NASA-ACROSS/across-server/issues/288)) ([e7a7a33](https://github.com/NASA-ACROSS/across-server/commit/e7a7a33b734425294a916793f391fbf3aca112cd))
