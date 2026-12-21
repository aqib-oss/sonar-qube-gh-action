# CHANGELOG

<!-- version list -->

## v1.2.19 (2026-12-21)

### Testing

- Check python-semantic-release pins match uv.lock
  ([#75](https://github.com/aqib-oss/sonar-qube-gh-action/pull/75),
  [`1883d34`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/1883d34c7e8168cef6143b5a627610a66286992a))


## v1.2.18 (2026-12-21)

### Chores

- **deps-dev**: Bump ruff from 0.17.3 to 0.17.8
  ([#72](https://github.com/aqib-oss/sonar-qube-gh-action/pull/72),
  [`9d72287`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9d722879e74aaf9e3a2be4ec9028f7948cf92766))

- **deps-dev**: Bump ruff-pre-commit to v0.17.8
  ([#72](https://github.com/aqib-oss/sonar-qube-gh-action/pull/72),
  [`9d72287`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9d722879e74aaf9e3a2be4ec9028f7948cf92766))


## v1.2.17 (2026-12-21)

### Continuous Integration

- Skip Sonar scan on Dependabot PRs and check ruff pin
  ([#74](https://github.com/aqib-oss/sonar-qube-gh-action/pull/74),
  [`d98a76f`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/d98a76f0bd1db6fc9573b10c21f2086b554294c6))


## v1.2.16 (2026-12-21)

### Testing

- Check uv version pins match uv.lock
  ([#73](https://github.com/aqib-oss/sonar-qube-gh-action/pull/73),
  [`950ea9c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/950ea9c8ce5bb59afb862a6e2269f83da127a780))

- Mark uv pin constants as Final ([#73](https://github.com/aqib-oss/sonar-qube-gh-action/pull/73),
  [`950ea9c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/950ea9c8ce5bb59afb862a6e2269f83da127a780))


## v1.2.15 (2026-12-21)

### Continuous Integration

- Switch Dependabot to the uv ecosystem
  ([#71](https://github.com/aqib-oss/sonar-qube-gh-action/pull/71),
  [`66ec022`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/66ec022398a5862a02349828585b357c59077fb1))


## v1.2.14 (2026-12-21)

### Chores

- **deps**: Update uv to 0.14.0 ([#70](https://github.com/aqib-oss/sonar-qube-gh-action/pull/70),
  [`19f535c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/19f535c00b7aa940dee7cbd5b67fd54678538c7d))


## v1.2.13 (2026-12-14)

### Bug Fixes

- **deps**: Bump filelock to 4.5.3 to resolve security alerts
  ([#68](https://github.com/aqib-oss/sonar-qube-gh-action/pull/68),
  [`3d71abd`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/3d71abd24b778e18c25ea1794fe195cecc024c6d))


## v1.2.12 (2026-10-28)

### Chores

- Update pre-commit hooks ([#67](https://github.com/aqib-oss/sonar-qube-gh-action/pull/67),
  [`c1788e4`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/c1788e48c704a9328639659149e4d9819c6728d5))


## v1.2.11 (2026-10-28)

### Documentation

- Replace Copilot instructions with AGENTS.md
  ([#66](https://github.com/aqib-oss/sonar-qube-gh-action/pull/66),
  [`7dd07e1`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/7dd07e1d1271495d9d0e7f1fddb2d4af941653ad))


## v1.2.10 (2026-10-28)

### Continuous Integration

- Create missing GitHub Release when re-running main workflow
  ([#65](https://github.com/aqib-oss/sonar-qube-gh-action/pull/65),
  [`ef27323`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/ef27323149f2c683db50a9965208fb3a4a340d83))


## v1.2.9 (2026-10-28)

### Continuous Integration

- Pin astral-sh/setup-uv to v10.3.2
  ([#64](https://github.com/aqib-oss/sonar-qube-gh-action/pull/64),
  [`9adb44e`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9adb44ed16247db4dd564a2fe8fc9e7e6928b39b))

- Upgrade GitHub Actions to Node.js 24 runtimes
  ([#64](https://github.com/aqib-oss/sonar-qube-gh-action/pull/64),
  [`9adb44e`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9adb44ed16247db4dd564a2fe8fc9e7e6928b39b))


## v1.2.8 (2026-10-28)

### Bug Fixes

- **deps**: Upgrade dependencies to resolve Dependabot security alerts
  ([#63](https://github.com/aqib-oss/sonar-qube-gh-action/pull/63),
  [`eb19267`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/eb1926767173de649965affaa806803f71b414f2))


## v1.2.7 (2026-02-16)

### Chores

- **deps**: Update virtualenv to v20.36.1
  ([#55](https://github.com/aqib-oss/sonar-qube-gh-action/pull/55),
  [`712abad`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/712abad969800556478b89ee785074f29c807dc5))

### Documentation

- Clarify uv syncing and workflow practices
  ([#55](https://github.com/aqib-oss/sonar-qube-gh-action/pull/55),
  [`712abad`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/712abad969800556478b89ee785074f29c807dc5))

- Clarify uv version synchronization across all environments
  ([#55](https://github.com/aqib-oss/sonar-qube-gh-action/pull/55),
  [`712abad`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/712abad969800556478b89ee785074f29c807dc5))

- Update copilot instructions for better workflow practices
  ([#55](https://github.com/aqib-oss/sonar-qube-gh-action/pull/55),
  [`712abad`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/712abad969800556478b89ee785074f29c807dc5))


## v1.2.6 (2026-02-16)

### Chores

- **deps**: Update virtualenv to v20.36.1
  ([#54](https://github.com/aqib-oss/sonar-qube-gh-action/pull/54),
  [`c0e3643`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/c0e36435e2a59857eba35965cbf665c1d7ee4610))


## v1.2.5 (2026-02-16)

### Chores

- **deps**: Update filelock to v3.24.2
  ([#53](https://github.com/aqib-oss/sonar-qube-gh-action/pull/53),
  [`3500757`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/35007579e2322416a2da06c6dbba8e8e9a163fdb))


## v1.2.4 (2026-02-16)

### Chores

- Update SonarQube scan action to v7.0.0
  ([#52](https://github.com/aqib-oss/sonar-qube-gh-action/pull/52),
  [`44b6d52`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/44b6d52f0ce7caf6a3b5655ed2b09008dcb58e74))

- **deps**: Update urllib3 to v2.6.3
  ([#52](https://github.com/aqib-oss/sonar-qube-gh-action/pull/52),
  [`44b6d52`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/44b6d52f0ce7caf6a3b5655ed2b09008dcb58e74))


## v1.2.3 (2026-02-16)

### Chores

- **deps**: Update urllib3 to v2.6.3
  ([#51](https://github.com/aqib-oss/sonar-qube-gh-action/pull/51),
  [`0b86368`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/0b86368bece5a9133a131770eccc1c85a14ab373))


## v1.2.2 (2026-02-16)

### Chores

- **deps**: Update uv to v0.10.2
  ([`7ee87fb`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/7ee87fb7fb8b6b992fa3a125384568ca57c50521))


## v1.2.1 (2026-02-16)

### Chores

- **deps**: Update python-semantic-release to v10.5.3
  ([#50](https://github.com/aqib-oss/sonar-qube-gh-action/pull/50),
  [`b7da9b1`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/b7da9b180246538ed35d7f6b588c8069a470c45f))


## v1.2.0 (2026-02-16)

### Chores

- Add pyright configuration file ([#49](https://github.com/aqib-oss/sonar-qube-gh-action/pull/49),
  [`4cb4cdd`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4cb4cddc85eb084796b5bf5bebda4977c32a22fd))

### Features

- Add GitHub Copilot instructions for repository
  ([#49](https://github.com/aqib-oss/sonar-qube-gh-action/pull/49),
  [`4cb4cdd`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4cb4cddc85eb084796b5bf5bebda4977c32a22fd))


## v1.1.17 (2025-08-05)

### Chores

- **deps**: Update python-semantic-release requirement
  ([#29](https://github.com/aqib-oss/sonar-qube-gh-action/pull/29),
  [`4501e7a`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4501e7ac6e6f9d363937e39a8ce03b95fa068eeb))

- **deps**: Update python-semantic-release requirement from ~=10.2.0 to ~=10.3.0
  ([#29](https://github.com/aqib-oss/sonar-qube-gh-action/pull/29),
  [`4501e7a`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4501e7ac6e6f9d363937e39a8ce03b95fa068eeb))


## v1.1.16 (2025-07-21)

### Chores

- **deps**: Update uv requirement from ~=0.7.14 to ~=0.8.0
  ([#28](https://github.com/aqib-oss/sonar-qube-gh-action/pull/28),
  [`ea7389e`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/ea7389e6a4801489822ad6a62d4a74dd9d4a366f))


## v1.1.15 (2025-07-02)

### Continuous Integration

- Upgrade PSR for UV integration update
  ([#27](https://github.com/aqib-oss/sonar-qube-gh-action/pull/27),
  [`ac1500c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/ac1500cec39bc4e0855343dc6358fb3894d82401))


## v1.1.14 (2025-06-24)

### Continuous Integration

- Clean up ([#26](https://github.com/aqib-oss/sonar-qube-gh-action/pull/26),
  [`772b230`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/772b2308475a6087600315f3079d1c4eb40463dd))


## v1.1.13 (2025-06-24)

### Chores

- Update uv.lock with new version
  ([`45b717f`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/45b717f38756af069380426cf1350e2a9d1da90f))

### Continuous Integration

- Try uv upgrade project ([#25](https://github.com/aqib-oss/sonar-qube-gh-action/pull/25),
  [`7efebef`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/7efebefb2dd282d9ad33a02bcb984d82c43b999e))


## v1.1.12 (2025-06-24)

### Chores

- Update uv.lock with new version
  ([`32b6f72`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/32b6f722efadcc2821ab166658e0dbd47d4eca54))

### Continuous Integration

- Install build deps ([#24](https://github.com/aqib-oss/sonar-qube-gh-action/pull/24),
  [`d2c15c5`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/d2c15c5b64542cae83b9a3864a87c652f510d458))

- No uv env needed ([#23](https://github.com/aqib-oss/sonar-qube-gh-action/pull/23),
  [`cd6ad8c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/cd6ad8c76b1bb321dca8aba1a959cd22ef064fc2))

- Update uv version ([#22](https://github.com/aqib-oss/sonar-qube-gh-action/pull/22),
  [`cfe5071`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/cfe507194d8fac061319ef8639b4a752529deb74))


## v1.1.11 (2025-06-24)

### Continuous Integration

- Create venv in home folder ([#21](https://github.com/aqib-oss/sonar-qube-gh-action/pull/21),
  [`17c67e9`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/17c67e9f633a5e821ecf1291e8c864712ac9ab82))


## v1.1.10 (2025-06-24)

### Chores

- Update uv.lock with new version
  ([`f253279`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/f253279ede981452891501b174f7c30d97564d8e))

### Continuous Integration

- Try git log ([#20](https://github.com/aqib-oss/sonar-qube-gh-action/pull/20),
  [`1801246`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/1801246402853029895a5de191db6e17b5a1eb57))


## v1.1.9 (2025-06-23)

### Continuous Integration

- Fix lock sync step ([#19](https://github.com/aqib-oss/sonar-qube-gh-action/pull/19),
  [`4f6cd62`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4f6cd62fda706d9b9a364274c6748a57c09550aa))


## v1.1.8 (2025-06-23)

### Continuous Integration

- Add back uv lock sync ([#18](https://github.com/aqib-oss/sonar-qube-gh-action/pull/18),
  [`2ce3d60`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/2ce3d60f6ca10ec5e67ba54902b2853f1cf1fc52))


## v1.1.7 (2025-06-22)

### Continuous Integration

- No checksum ([#17](https://github.com/aqib-oss/sonar-qube-gh-action/pull/17),
  [`94b896c`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/94b896c0988ebdbe4751e7fba0f0913e86ece86e))

- Use git log to know if new commit is done
  ([#16](https://github.com/aqib-oss/sonar-qube-gh-action/pull/16),
  [`4bc59c8`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/4bc59c813186e3986cd454d8522a5bfdbd82799b))


## v1.1.6 (2025-06-22)

### Continuous Integration

- Remove indentation ([#15](https://github.com/aqib-oss/sonar-qube-gh-action/pull/15),
  [`4052210`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/40522109d234cd607e8d0c3912732f3c20d73456))


## v1.1.5 (2025-06-22)

### Documentation

- Move comments ([#14](https://github.com/aqib-oss/sonar-qube-gh-action/pull/14),
  [`f2d7b95`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/f2d7b954bc5963c1597eef92ecec5154debb0f5c))


## v1.1.4 (2025-06-22)

### Chores

- Update uv.lock with new version
  ([`2c67ff5`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/2c67ff5c05b6d119803469bf8602d4f6aed6e354))

### Continuous Integration

- Upgrade PSR - handle uv lock file
  ([#13](https://github.com/aqib-oss/sonar-qube-gh-action/pull/13),
  [`bf1584e`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/bf1584eff16b4897e647cc00de69dc62faf0bd8a))


## v1.1.3 (2025-06-16)

### Chores

- Update uv.lock with new version
  ([`9a4f1b4`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9a4f1b463c8f56404f7ff165acb740a42d5bfbd7))

### Documentation

- Minor updates ([#12](https://github.com/aqib-oss/sonar-qube-gh-action/pull/12),
  [`c4e20ed`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/c4e20ed3c9eceef49c354418d2bd190afc68f704))


## v1.1.2 (2025-06-15)

### Chores

- Update uv.lock with new version
  ([`21b0e59`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/21b0e59361499afcac8231f25a56b78047a47d97))

### Refactoring

- Remove the pre-check step as it does not seem to be needed
  ([#11](https://github.com/aqib-oss/sonar-qube-gh-action/pull/11),
  [`9e643c0`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/9e643c01af8cec19fb67777f36bd016cf827e7ea))


## v1.1.1 (2025-06-15)

### Continuous Integration

- Sync version in uv lock file ([#10](https://github.com/aqib-oss/sonar-qube-gh-action/pull/10),
  [`7c7d07d`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/7c7d07d05ecc2926512f69935893feddde46f1a8))


## v1.1.0 (2025-06-09)

### Features

- Dockerize ([#9](https://github.com/aqib-oss/sonar-qube-gh-action/pull/9),
  [`e520649`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/e520649fc14c92bd51a98febc5cf0809c1d940ee))


## v1.0.0 (2025-06-07)

### Features

- Upgrade python semantic release ([#8](https://github.com/aqib-oss/sonar-qube-gh-action/pull/8),
  [`8bf500a`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/8bf500ae69fc9f20e3c829a4dc12017e620c6021))


## v0.1.2 (2025-05-20)

### Chores

- Minor updates to docs and config
  ([`46e4fd5`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/46e4fd5d99dc6ddb8d0e52d2f5e9c47d4f7e984f))

### Continuous Integration

- Remove deprecated reviewers config ([#7](https://github.com/aqib-oss/sonar-qube-gh-action/pull/7),
  [`2de6400`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/2de6400934b59a6fa3a1c5f907954edd792e739c))

### Documentation

- Update README ([#6](https://github.com/aqib-oss/sonar-qube-gh-action/pull/6),
  [`0effa15`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/0effa15155ef02746dc523762f60f4e156955a70))

* docs: Update README

* Update uv lock file


## v0.1.1 (2025-03-25)

### Bug Fixes

- Use named env ([#5](https://github.com/aqib-oss/sonar-qube-gh-action/pull/5),
  [`d46eedb`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/d46eedb633235f1b6185371a718220cfa5de1411))

* fix: Use named env

* Correct sourcing

* Update uv lock file


## v0.1.0 (2025-03-24)

### Bug Fixes

- Build command for SemVer action needs uv installed
  ([#3](https://github.com/aqib-oss/sonar-qube-gh-action/pull/3),
  [`3d6053e`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/3d6053ea09e04022c410d4d7ae9c40b6bae38bab))

- Source uv loc after installation ([#4](https://github.com/aqib-oss/sonar-qube-gh-action/pull/4),
  [`7ca7c31`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/7ca7c311ea3f649e4cda22a6aa91cc2775bc50e3))

- Workflow SemVer GH token ([#2](https://github.com/aqib-oss/sonar-qube-gh-action/pull/2),
  [`a28963d`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/a28963d5e39dcf5acd7e24141254f5649ff4d56c))

### Features

- Main changes ([#1](https://github.com/aqib-oss/sonar-qube-gh-action/pull/1),
  [`1d3e341`](https://github.com/aqib-oss/sonar-qube-gh-action/commit/1d3e34113918876ad9d5beb4c4b7adaabfd5ca1f))
