cmake_minimum_required(VERSION 3.20)
if(NOT CMAKE_HOST_SYSTEM_NAME STREQUAL "Linux")
  message(FATAL_ERROR "Native build requires Linux x86-64.")
endif()
project(CircuitToKernel LANGUAGES C CXX ASM)

if(NOT CMAKE_SYSTEM_NAME STREQUAL "Linux")
  message(FATAL_ERROR "Native build requires Linux.")
endif()
if(NOT CMAKE_SYSTEM_PROCESSOR MATCHES "^(x86_64|amd64|AMD64)$")
  message(FATAL_ERROR "The assembly target requires Linux x86-64.")
endif()

set(CMAKE_C_STANDARD 17)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(CMAKE_C_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_executable(memory_lab c/memory_lab.c)
add_executable(pointer_lab c/pointer_lab.c)
add_executable(modern_cpp_lab cpp/modern_cpp_lab.cpp)
add_executable(asm_sum assembly/sum_driver.c assembly/sum_x86_64.s)

find_package(Threads REQUIRED)
add_executable(process_thread_lab os-lab/process_thread_lab.c)
target_link_libraries(process_thread_lab PRIVATE Threads::Threads)

# Compile the implementation once and link independent test executables.
add_library(ctk_c_core STATIC
  c/src/01_array_stats.c
  c/src/02_dynamic_buffer.c
  c/src/03_struct_record.c
  c/src/04_swap_pointers.c
  c/src/06_heap_copy.c
  c/src/07_debug_bounds.c)
target_include_directories(ctk_c_core PUBLIC
  "${CMAKE_CURRENT_SOURCE_DIR}/c/include")

add_library(ctk_cpp_core STATIC
  cpp/src/01_vector_stats.cpp
  cpp/src/02_raii_resource.cpp
  cpp/src/03_bank_account.cpp
  cpp/src/04_word_frequency.cpp
  cpp/src/05_smart_pointer_tree.cpp
  cpp/src/07_exception_parse.cpp)
target_include_directories(ctk_cpp_core PUBLIC
  "${CMAKE_CURRENT_SOURCE_DIR}/cpp/include")


include(CTest)
if(BUILD_TESTING)
  add_executable(test_c_implementations c/tests/test_c_implementations.c)
  target_link_libraries(test_c_implementations PRIVATE ctk_c_core)

  add_executable(test_c_implementations_extended
    c/tests/test_c_implementations_extended.c)
  target_link_libraries(test_c_implementations_extended PRIVATE ctk_c_core)

  add_executable(c_file_cli_sum c/src/05_file_cli_sum.c)

  add_executable(test_cpp_implementations cpp/tests/test_cpp_implementations.cpp)
  target_link_libraries(test_cpp_implementations PRIVATE ctk_cpp_core)

  add_executable(test_cpp_implementations_extended
    cpp/tests/test_cpp_implementations_extended.cpp)
  target_link_libraries(test_cpp_implementations_extended PRIVATE ctk_cpp_core)

  add_test(NAME c_core_behavior COMMAND test_c_implementations)
  add_test(NAME c_extended_behavior COMMAND test_c_implementations_extended)
  add_test(NAME c_cli_behavior COMMAND bash
    "${CMAKE_SOURCE_DIR}/tests/test_c_cli_behavior.sh" "$<TARGET_FILE:c_file_cli_sum>")
  add_test(NAME cpp_core_behavior COMMAND test_cpp_implementations)
  add_test(NAME cpp_extended_behavior COMMAND test_cpp_implementations_extended)

  find_package(Java REQUIRED COMPONENTS Runtime Development)
  set(JAVA_SOURCES
    java/src/BankAccount.java
    java/src/ShapeArea.java
    java/src/WordCount.java
    java/src/GenericBox.java
    java/src/StrictIntParser.java
    java/tests/BankAccountTest.java
    java/tests/JavaImplementationBehaviorTest.java)
  set(JAVA_OUTPUT_DIR "${CMAKE_CURRENT_BINARY_DIR}/java_test_classes")
  file(MAKE_DIRECTORY "${JAVA_OUTPUT_DIR}")
  add_custom_command(OUTPUT "${JAVA_OUTPUT_DIR}/.compiled.stamp"
    COMMAND "${Java_JAVAC_EXECUTABLE}" -d "${JAVA_OUTPUT_DIR}"
      ${JAVA_SOURCES}
    COMMAND "${CMAKE_COMMAND}" -E touch "${JAVA_OUTPUT_DIR}/.compiled.stamp"
    DEPENDS ${JAVA_SOURCES}
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    COMMENT "Compiling Java implementation and behavioral test classes"
    VERBATIM)
  add_custom_target(java_behavior_tests ALL DEPENDS "${JAVA_OUTPUT_DIR}/.compiled.stamp")
  add_test(NAME java_bank_account_behavior
    COMMAND "${Java_JAVA_EXECUTABLE}" -cp "${JAVA_OUTPUT_DIR}" BankAccountTest)
  add_test(NAME java_implementation_suite
    COMMAND "${Java_JAVA_EXECUTABLE}" -cp "${JAVA_OUTPUT_DIR}" JavaImplementationBehaviorTest)
endif()
