cmake_minimum_required(VERSION 3.18)
project(mymath LANGUAGES CXX)

# דרישת C++ מודרני
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# מוצאים את pybind11 דרך ההתקנה של pip
# אם CMake לא מוצא אוטומטית, נעביר -Dpybind11_DIR=... בשורת הפקודה (מוסבר בהמשך)
find_package(pybind11 CONFIG REQUIRED)

# יוצרים מודול פייתון בשם mymath (שם זה חייב להתאים ל-PYBIND11_MODULE)
pybind11_add_module(mymath src/mymath.cpp)

# אופציונלי: תיאור קצר למודול
set_target_properties(mymath PROPERTIES
  OUTPUT_NAME "mymath"
)

# הבטחת סימבולים מלאים ב־Debug ל־MSVC (PDB מלא וניפוי אופטימיזציות)
if (MSVC)
  target_compile_options(mymath PRIVATE
    $<$<CONFIG:Debug>:/Zi /Od>
  )
  target_link_options(mymath PRIVATE
    $<$<CONFIG:Debug>:/DEBUG:FULL>
  )
endif()