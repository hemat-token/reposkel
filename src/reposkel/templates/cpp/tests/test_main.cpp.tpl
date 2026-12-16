#include <cstdlib>
#include <cstring>
#include <iostream>

#include "@@package@@/@@package@@.hpp"

int main() {
    if (std::strlen(@@package@@::version()) == 0) {
        std::cerr << "version must not be empty\n";
        return EXIT_FAILURE;
    }
    return EXIT_SUCCESS;
}
