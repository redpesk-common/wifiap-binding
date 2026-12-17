# Installation

## From package

You can run the same command on a target running a redpesk OS or in the [SDK container]({% chapter_link sdk-container-doc.overview %}) (development mode).

```bash
dnf install wifiap-binding
```

## From sources

When developing inside the SDK container, run the following command to install the build dependencies:

```bash
dnf builddep wifiap-binding
```

Then clone and build from sources:

```bash
git clone https://github.com/redpesk-common/wifiap-binding.git
cd wifiap-binding
mkdir build
cd build
cmake ..
make
```

> Note: To rebuild all (including application framework) from sources, please refer to this [chapter]({% chapter_link host-build-doc.build-framework-on-your-computer %}).
