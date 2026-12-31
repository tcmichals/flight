# @impl [SPEC-FLIGHT-03] docs/SPECIFICATION.md: build glue only, no product code. The workspace root links here.
cmake_minimum_required(VERSION 3.21)
project(flight LANGUAGES C CXX ASM)

find_package(Python3 REQUIRED COMPONENTS Interpreter)
enable_testing()

# @impl [SPEC-FLIGHT-01] docs/SPECIFICATION.md: this workspace's AbstractX, passed in, never searched for.
set(ABSTRACTX_PATH "${CMAKE_CURRENT_SOURCE_DIR}/AbstractX" CACHE PATH "AbstractX used by every project" FORCE)

# ETL only, at the commit AbstractX pins; its other submodules are for other targets.
if(NOT EXISTS "${ABSTRACTX_PATH}/third_party/etl/include/etl/memory_model.h")
    execute_process(
        COMMAND git -C "${ABSTRACTX_PATH}" submodule update --init --depth 1 third_party/etl
        COMMAND_ERROR_IS_FATAL ANY)
endif()

add_subdirectory(AbstractX)

# @impl [SPEC-FLIGHT-03] docs/SPECIFICATION.md: inav keeps its own abstractx::Task engine
# (abstractx_engine/coroutine_task.hpp), so it turns off AbstractX's Task aliases ([SPEC-ARCH-17]).
add_compile_definitions(ABSTRACTX_NO_TASK_ALIASES)
add_subdirectory(inav)

# @impl [SPEC-FLIGHT-14] docs/SPECIFICATION.md: abstractx-fpga's own tests, run with: ctest --preset fpga
set(FPGA_DIR "${CMAKE_CURRENT_SOURCE_DIR}/abstractx-fpga")
set(OSS_CAD_SUITE "$ENV{HOME}/.tools/oss-cad-suite" CACHE PATH "OSS CAD Suite (Verilator, Icarus Verilog, cocotb)")
find_program(UV_EXECUTABLE uv HINTS "$ENV{HOME}/.local/bin")
if(EXISTS "${OSS_CAD_SUITE}/environment" AND UV_EXECUTABLE)
    set(FPGA_TESTS_DISABLED FALSE)
else()
    set(FPGA_TESTS_DISABLED TRUE)
    message(WARNING "FPGA tests disabled: OSS CAD Suite (${OSS_CAD_SUITE}) or uv not found")
endif()
function(add_fpga_test name command)
    add_test(NAME ${name} COMMAND bash -c "source '${OSS_CAD_SUITE}/environment' && ${command}")
    set_tests_properties(${name} PROPERTIES WORKING_DIRECTORY "${FPGA_DIR}" LABELS fpga DISABLED ${FPGA_TESTS_DISABLED})
endfunction()
add_fpga_test(fpga-design "'${UV_EXECUTABLE}' run pytest -q")
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${FPGA_DIR}/sim/CMakeLists.txt")
file(STRINGS "${FPGA_DIR}/sim/CMakeLists.txt" FPGA_COCOTB REGEX "^ *add_cocotb_test\\(")
foreach(line IN LISTS FPGA_COCOTB)
    string(REGEX REPLACE "^ *add_cocotb_test\\( *([^ ]+).*" "\\1" name "${line}")
    add_fpga_test(fpga-${name} "python3 -B tools/run_cocotb.py --only '${name}'")
endforeach()

# @impl [SPEC-FLIGHT-28] docs/SPECIFICATION.md: the ESC configurator's Studio tab against abstractx-fpga's simulated ESCs.
# The configurator is not in the manifest: name its checkout with -DESC_CONFIGURATOR=<folder>; without it both tests are skipped.
set(ESC_CONFIGURATOR "$ENV{ESC_CONFIGURATOR}" CACHE PATH "Checkout of python-imgui-esc-configurator (branch with studio_plugin/)")
foreach(part worker screen)
    add_fpga_test(esc-studio-${part}
        "'${Python3_EXECUTABLE}' -B '${CMAKE_CURRENT_SOURCE_DIR}/flight/tools/test_esc_studio.py' '${ESC_CONFIGURATOR}' ${part}")
    set_tests_properties(esc-studio-${part} PROPERTIES SKIP_RETURN_CODE 4 TIMEOUT 900 RUN_SERIAL TRUE)
endforeach()

# @impl [SPEC-FLIGHT-06] docs/SPECIFICATION.md: AbstractX's tools, run from its checkout with --root, not copied.
set(FLIGHT_SPECTRACE "${Python3_EXECUTABLE}" -B "${ABSTRACTX_PATH}/tools/spectrace_matrix.py"
    --root "${CMAKE_CURRENT_SOURCE_DIR}/flight")
add_custom_target(flight-spectrace
    COMMAND ${FLIGHT_SPECTRACE} --check-skills
    COMMAND ${FLIGHT_SPECTRACE} --check-drift
    COMMAND ${FLIGHT_SPECTRACE} --check-verifies
    VERBATIM)
add_custom_target(flight-matrix COMMAND ${FLIGHT_SPECTRACE} --matrix VERBATIM)
add_custom_target(flight-isolation
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/flight/tools/check_isolation.py" "${CMAKE_CURRENT_SOURCE_DIR}"
    VERBATIM)
add_custom_target(flight-status
    COMMAND repo forall -c "printf '%-16s %s\\n' $REPO_PROJECT $(git rev-parse --short HEAD)"
    WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
    VERBATIM)
