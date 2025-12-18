FROM nvidia/cuda:12.0-devel-ubuntu20.04

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    curl \
    ca-certificates \
    libomp-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy source files
COPY . .

# Create build directory
RUN mkdir build

WORKDIR /build

# Configure with CMake
RUN cmake .. -DCMAKE_BUILD_TYPE=Release

# Build the project
RUN make -j$(nproc)

# Expose port
EXPOSE 8082

# Run the application
CMD ["./cpp-breaker"]