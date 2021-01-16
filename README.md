# Protocol Buffers GN Build Support

This repository contains
[GN build system](https://gn.googlesource.com/gn/+/HEAD/) support for
[Protocol Buffers](https://github.com/protocolbuffers/protobuf). It's in its own
repository because it needs to be shared by
[Fuchsia](https://fuchsia.googlesource.com/fuchsia/) and
[Cobalt](https://fuchsia.googlesource.com/cobalt/).

The code expects the protobuf repository to be checked out in a sub-directory
named "src".
