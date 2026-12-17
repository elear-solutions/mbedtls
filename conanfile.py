from conans import ConanFile, CMake


class MbedtlsConan(ConanFile):
    name = "mbedtls"
    version = "0.0.1"
    license = "Apache-2.0"
    url = "https://github.com/elear-solutions/mbedtls"
    description = "Mbed TLS packaged for coco (upstream CMake; default config plus RFC 8449 record_size_limit)"
    settings = "os", "compiler", "build_type", "arch"
    options = {
        "shared": [True, False],
        "cmake_build_type": ["Debug", "Release"],
    }
    default_options = {"shared": False, "cmake_build_type": "Release"}
    generators = "cmake"

    def build(self):
        cmake = CMake(self)
        cmake.definitions["CMAKE_BUILD_TYPE"] = str(self.options.cmake_build_type)
        cmake.definitions["USE_SHARED_MBEDTLS_LIBRARY"] = "OFF"
        cmake.definitions["USE_STATIC_MBEDTLS_LIBRARY"] = "ON"
        cmake.definitions["ENABLE_PROGRAMS"] = "OFF"
        cmake.definitions["ENABLE_TESTING"] = "OFF"
        cmake.definitions["MBEDTLS_FATAL_WARNINGS"] = "OFF"
        cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = "ON"
        cmake.configure(source_folder=".")
        cmake.build()
        cmake.install()

    def package(self):
        self.copy("*", dst="include", src="package/include")
        self.copy("*.a", dst="lib", src="package/lib", keep_path=False)

    def package_info(self):
        self.cpp_info.libs = ["mbedtls", "mbedx509", "mbedcrypto"]