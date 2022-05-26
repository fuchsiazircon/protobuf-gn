import subprocess

gn_in = open("BUILD.gn.in", "rb")
gn_file = gn_in.read()
gn_in.close()

def get_files(negatives, path):
    cmd = ["git", "ls-files", "--"]
    for negative in negatives:
        cmd.append(":!%s"%negative)
    cmd.append(path)
    git_ls = subprocess.Popen(cmd, stdout=subprocess.PIPE, cwd="../../../../third_party/protobuf")
    sed1 = subprocess.Popen(["sed", "s/^/\"/"], stdin=git_ls.stdout, stdout=subprocess.PIPE)
    return subprocess.check_output(["sed", "s/$/\",/"], stdin=sed1.stdout)

gn_file = gn_file.replace(b"PROTOBUF_LITE_PUBLIC", get_files(["*/compiler/*", "*/testing/*", "*/util/*"], "src/google/protobuf/*.h"))
gn_file = gn_file.replace(b"PROTOBUF_FULL_PUBLIC", get_files(["*/compiler/*", "*/testing/*"], "src/google/protobuf/*.h"))
gn_file = gn_file.replace(b"PROTOC_LIB_SOURCES", get_files(["*/main.cc", "*test*", "*mock*"], "src/google/protobuf/compiler/*.cc"))

gn_file = subprocess.check_output(["gn","format", "--stdin"], input=gn_file)

gn_out = open("BUILD.gn", "wb")
gn_out.write(gn_file)
