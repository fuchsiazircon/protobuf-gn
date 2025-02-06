// Copyright 2025 The Fuchsia Authors. All rights reserved.
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

#include <string>

#include "absl/strings/str_replace.h"

namespace upb {
namespace generator {

namespace {

std::string MangleName(std::string_view name) {
  return absl::StrReplaceAll(name, {{"_", "_0"}, {".", "__"}});
}

}  // namespace

// This function is called by src/google/protobuf/compiler/rust/message.cc
// even though the protoc library does not use upb_generator. Trying to depend
// or compiler //third_party/protobuf/upb_generator fails due to the lack of
// auto-generated headers and pulls in abseil-cpp link-time dependencies.
//
// It is just simpler to make an empty version here to get the protoc compiler
// compiled properly in GN.
void MessageInit(std::string_view) {}

// Similarly, this is called from src/google/protobuf/compiler/rust/upb_helpers.cc
std::string MiniTableMessageVarName(std::string_view full_name) {
  return MangleName(full_name) + "_msg_init";
}

}  // namespace generator
}  // namespace upb
