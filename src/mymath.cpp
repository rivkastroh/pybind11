#include <pybind11/pybind11.h>
#include <iostream>
// #ifdef _WIN32
// #  include <windows.h>
// #endif

namespace py = pybind11;

// פונקציה שמדפיסה hello world, מחשבת x+y, מדפיסה את הסכום ומחזירה אותו
int add(int x, int y) {
    std::cout << "hello world" << std::endl;
    int s = x + y;
    std::cout << "sum = " << s << std::endl;
    return s;
}

// נקודת הכניסה למודול ההרחבה. השם חייב להתאים לשם המודול (mymath)
PYBIND11_MODULE(mymath, m) {
    m.doc() = "Minimal pybind11 example: add(x,y) prints and returns x+y";
    m.def("add", &add,
          py::arg("x"), py::arg("y"),
          "Print 'hello world', compute x+y, print the sum, and return it");
}