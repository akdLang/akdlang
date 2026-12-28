# Release procedure

The alpha.1 package is the last published prerelease. Alpha.2 is a candidate under acceptance; no PPA or signed release is claimed. The owner publishes using their account and key.

## Build and verify

Version declarations in version.h and debian/changelog must agree. On Ubuntu 24.04 amd64:

```bash
sudo apt update
sudo apt install git build-essential binutils libgmp-dev python3 debhelper po-debconf fakeroot
./package.sh
sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb
./vscode/package.sh
```

The package script writes the .deb and SHA256SUMS under dist/. Use the clean Ubuntu package tests and validate the corresponding VSIX.

Download release-candidate-<sha>-<attempt> from a successful [Actions](https://github.com/thiagoalanjs/akdlang/actions) run. It includes the package, VSIX, manifest and SOURCE_COMMIT. Verify hashes and source revision before accepting. The artifact is not an official release.

## Publish a candidate

After the full quality gate, review and clean-machine acceptance, build from the final main revision and revalidate. Tag that exact commit, mark it as a prerelease until 1.0.0, publish the matching .deb and .vsix, and produce SHA256SUMS after replacing ~ with - in the Debian asset name for GitHub. Sign the manifest with the owner's GPG key when available. Do not reuse artifacts from an earlier revision. Do not publish without owner authorization.

## PPA (not yet published)

A valid maintainer email, Launchpad account with registered GPG key, available team/repository name and owner approval are still required. Current placeholder email is not accepted by Launchpad. The proposed channels must not be advertised as available until registered.

Use ./package.sh --source, sign the .changes file with debsign, and submit using dput to the authorized PPA. Launchpad builds the source. Uploaded versions cannot be replaced; increment the package version for corrections. See the [original publication record](https://github.com/thiagoalanjs/akdlang/blob/01937681643f8cd412b281c0820162e25902d906/docs/PUBLICACAO.md) for historical checksums.
