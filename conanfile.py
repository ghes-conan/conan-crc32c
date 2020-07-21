from conans import ConanFile, CMake


class GoogleCRC32CConan(ConanFile):
    name = "crc32c"
    version = "1.1.0"
    url = "https://github.com/google/crc32c/archive/{}.tar.gz".format(version)
    homepage = "https://github.com/google/crc32c"
    settings = "os", "compiler", "build_type", "arch"
    generators = "cmake"
    license = "BSD"
    description = "CRC32C implementation with support for CPU-specific acceleration instructions"
    requires = ()
    exports = ["CMakeLists.txt"]
    build_requires = ()
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def source(self):
        self.run("git clone https://github.com/google/crc32c.git")
        self.run("cd crc32c && git checkout {}".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True
        cmake.definitions["CRC32C_BUILD_TESTS"] = 0
        cmake.definitions["CRC32C_BUILD_BENCHMARKS"] = 0
        cmake.definitions["CRC32C_USE_GLOG"] = 0
        cmake.configure()
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build()

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["crc32c"]
