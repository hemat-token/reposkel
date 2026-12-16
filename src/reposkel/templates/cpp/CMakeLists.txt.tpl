cmake_minimum_required(VERSION 3.20)

project(@@slug@@ VERSION 0.1.0 DESCRIPTION @@description_q@@ LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_library(@@package@@ src/@@package@@.cpp)
target_include_directories(@@package@@ PUBLIC include)
if(MSVC)
  target_compile_options(@@package@@ PRIVATE /W4)
else()
  target_compile_options(@@package@@ PRIVATE -Wall -Wextra -Wpedantic)
endif()

include(CTest)
if(BUILD_TESTING)
  add_executable(@@package@@_tests tests/test_main.cpp)
  target_link_libraries(@@package@@_tests PRIVATE @@package@@)
  add_test(NAME @@package@@_tests COMMAND @@package@@_tests)
endif()
