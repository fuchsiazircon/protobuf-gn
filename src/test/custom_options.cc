#include "gtest/gtest.h"
#include "third_party/protobuf/test/custom_options.pb.h"

namespace {
TEST(CustomOptions, MessageOption) {
  EXPECT_EQ("Hello world!",
            MyMessage::descriptor()->options().GetExtension(my_option));
}
}  // namespace
