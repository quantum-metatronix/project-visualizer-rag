# Makefile for Horse Form Reader
CXX = g++
CXXFLAGS = -std=c++11 -Wall -Wextra -O2
TARGET = horse_form_reader
SOURCE = horse_form_reader.cpp

# Default target
all: $(TARGET)

# Build the main executable
$(TARGET): $(SOURCE)
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(SOURCE)

# Clean build artifacts
clean:
	rm -f $(TARGET)

# Install (copy to /usr/local/bin)
install: $(TARGET)
	sudo cp $(TARGET) /usr/local/bin/

# Uninstall
uninstall:
	sudo rm -f /usr/local/bin/$(TARGET)

# Create sample data file
sample-data:
	@echo "Creating sample race form data..."
	@echo "RACE: Race 1 - Maiden Plate" > race_form.txt
	@echo "DATE: 2024-01-15" >> race_form.txt
	@echo "TRACK: Greyville" >> race_form.txt
	@echo "DISTANCE: 1200" >> race_form.txt
	@echo "GOING: Good" >> race_form.txt
	@echo "HORSE: Thunder Bolt, Age:3, Sex:C, Rating:75, Trainer:J Smith, Jockey:M Johnson, Weight:58.5, Barrier:4, Odds:3.50" >> race_form.txt
	@echo "HORSE: Lightning Strike, Age:4, Sex:G, Rating:82, Trainer:A Brown, Jockey:P Wilson, Weight:59.0, Barrier:2, Odds:2.80" >> race_form.txt
	@echo "HORSE: Storm Chaser, Age:3, Sex:F, Rating:70, Trainer:R Davis, Jockey:S Taylor, Weight:57.0, Barrier:6, Odds:5.20" >> race_form.txt
	@echo "" >> race_form.txt
	@echo "RACE: Race 2 - Handicap" >> race_form.txt
	@echo "DATE: 2024-01-15" >> race_form.txt
	@echo "TRACK: Greyville" >> race_form.txt
	@echo "DISTANCE: 1600" >> race_form.txt
	@echo "GOING: Soft" >> race_form.txt
	@echo "HORSE: Golden Arrow, Age:5, Sex:G, Rating:88, Trainer:M White, Jockey:D Anderson, Weight:60.5, Barrier:1, Odds:2.10" >> race_form.txt
	@echo "HORSE: Silver Bullet, Age:4, Sex:C, Rating:85, Trainer:K Green, Jockey:L Martinez, Weight:58.0, Barrier:3, Odds:4.20" >> race_form.txt
	@echo "Sample data created in race_form.txt"

# Run the application
run: $(TARGET)
	./$(TARGET)

# Debug build
debug: CXXFLAGS += -g -DDEBUG
debug: $(TARGET)

# Help target
help:
	@echo "Available targets:"
	@echo "  all         - Build the application (default)"
	@echo "  clean       - Remove build artifacts"
	@echo "  install     - Install to /usr/local/bin"
	@echo "  uninstall   - Remove from /usr/local/bin"
	@echo "  sample-data - Create sample race form data file"
	@echo "  run         - Build and run the application"
	@echo "  debug       - Build with debug symbols"
	@echo "  help        - Show this help message"

.PHONY: all clean install uninstall sample-data run debug help

