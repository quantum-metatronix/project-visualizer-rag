#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <map>
#include <regex>
#include <sstream>
#include <algorithm>

// Simple GUI framework simulation (in real implementation, use Qt, GTK, or similar)
class SimpleGUI {
private:
    std::string title;
    std::vector<std::string> menu_items;
    std::map<std::string, std::string> form_data;

public:
    SimpleGUI(const std::string& app_title) : title(app_title) {}
    
    void addMenuItem(const std::string& item) {
        menu_items.push_back(item);
    }
    
    void showMainWindow() {
        std::cout << "=== " << title << " ===" << std::endl;
        std::cout << "Main Menu:" << std::endl;
        for (size_t i = 0; i < menu_items.size(); ++i) {
            std::cout << (i + 1) << ". " << menu_items[i] << std::endl;
        }
        std::cout << "0. Exit" << std::endl;
    }
    
    int getUserChoice() {
        int choice;
        std::cout << "Enter your choice: ";
        std::cin >> choice;
        return choice;
    }
    
    void showMessage(const std::string& message) {
        std::cout << "\n[INFO] " << message << std::endl;
    }
    
    void showError(const std::string& error) {
        std::cout << "\n[ERROR] " << error << std::endl;
    }
    
    std::string getInput(const std::string& prompt) {
        std::string input;
        std::cout << prompt << ": ";
        std::cin.ignore();
        std::getline(std::cin, input);
        return input;
    }
};

// Horse data structure
struct Horse {
    std::string name;
    int age;
    std::string sex;
    int rating;
    std::string trainer;
    std::string jockey;
    double weight;
    int barrier;
    std::vector<std::string> recent_form;
    double odds;
    
    Horse() : age(0), rating(0), weight(0.0), barrier(0), odds(0.0) {}
};

// Race data structure
struct Race {
    std::string race_name;
    std::string date;
    std::string time;
    std::string track;
    int distance;
    std::string going;
    std::vector<Horse> horses;
};

class HorseFormReader {
private:
    SimpleGUI gui;
    std::vector<Race> races;
    
public:
    HorseFormReader() : gui("Horse Form Reader v1.0") {
        gui.addMenuItem("Load Race Form File");
        gui.addMenuItem("Parse Race Data");
        gui.addMenuItem("Analyze Horse Performance");
        gui.addMenuItem("Generate Predictions");
        gui.addMenuItem("Export Results");
        gui.addMenuItem("View Statistics");
    }
    
    void run() {
        bool running = true;
        
        while (running) {
            gui.showMainWindow();
            int choice = gui.getUserChoice();
            
            switch (choice) {
                case 1:
                    loadRaceFormFile();
                    break;
                case 2:
                    parseRaceData();
                    break;
                case 3:
                    analyzeHorsePerformance();
                    break;
                case 4:
                    generatePredictions();
                    break;
                case 5:
                    exportResults();
                    break;
                case 6:
                    viewStatistics();
                    break;
                case 0:
                    running = false;
                    gui.showMessage("Goodbye!");
                    break;
                default:
                    gui.showError("Invalid choice. Please try again.");
            }
        }
    }
    
private:
    void loadRaceFormFile() {
        std::string filename = gui.getInput("Enter race form file path");
        
        std::ifstream file(filename);
        if (!file.is_open()) {
            gui.showError("Could not open file: " + filename);
            return;
        }
        
        std::string line;
        Race current_race;
        bool in_race_section = false;
        
        while (std::getline(file, line)) {
            if (line.find("RACE:") == 0) {
                if (in_race_section && !current_race.horses.empty()) {
                    races.push_back(current_race);
                }
                current_race = Race();
                current_race.race_name = line.substr(5);
                in_race_section = true;
            } else if (line.find("DATE:") == 0) {
                current_race.date = line.substr(5);
            } else if (line.find("TRACK:") == 0) {
                current_race.track = line.substr(6);
            } else if (line.find("DISTANCE:") == 0) {
                current_race.distance = std::stoi(line.substr(9));
            } else if (line.find("GOING:") == 0) {
                current_race.going = line.substr(6);
            } else if (line.find("HORSE:") == 0) {
                Horse horse = parseHorseLine(line);
                current_race.horses.push_back(horse);
            }
        }
        
        if (in_race_section && !current_race.horses.empty()) {
            races.push_back(current_race);
        }
        
        file.close();
        gui.showMessage("Loaded " + std::to_string(races.size()) + " races from file");
    }
    
    Horse parseHorseLine(const std::string& line) {
        Horse horse;
        
        // Simple parsing - in real implementation, use more sophisticated parsing
        std::regex horse_regex(R"(HORSE:\s*([^,]+),\s*Age:(\d+),\s*Sex:([MFG]),\s*Rating:(\d+),\s*Trainer:([^,]+),\s*Jockey:([^,]+),\s*Weight:([\d.]+),\s*Barrier:(\d+),\s*Odds:([\d.]+))");
        std::smatch matches;
        
        if (std::regex_search(line, matches, horse_regex)) {
            horse.name = matches[1].str();
            horse.age = std::stoi(matches[2].str());
            horse.sex = matches[3].str();
            horse.rating = std::stoi(matches[4].str());
            horse.trainer = matches[5].str();
            horse.jockey = matches[6].str();
            horse.weight = std::stod(matches[7].str());
            horse.barrier = std::stoi(matches[8].str());
            horse.odds = std::stod(matches[9].str());
        } else {
            // Fallback simple parsing
            horse.name = "Unknown Horse";
        }
        
        return horse;
    }
    
    void parseRaceData() {
        if (races.empty()) {
            gui.showError("No race data loaded. Please load a race form file first.");
            return;
        }
        
        gui.showMessage("Parsing race data...");
        
        for (auto& race : races) {
            // Calculate additional metrics for each horse
            for (auto& horse : race.horses) {
                calculateHorseMetrics(horse, race);
            }
        }
        
        gui.showMessage("Race data parsed successfully");
    }
    
    void calculateHorseMetrics(Horse& horse, const Race& race) {
        // Calculate speed rating based on distance and track condition
        double speed_rating = calculateSpeedRating(horse, race);
        
        // Calculate form score based on recent performances
        double form_score = calculateFormScore(horse);
        
        // Calculate trainer/jockey combination score
        double combo_score = calculateComboScore(horse);
        
        // Store calculated metrics (in real implementation, add these to Horse struct)
        std::cout << "Calculated metrics for " << horse.name << ":" << std::endl;
        std::cout << "  Speed Rating: " << speed_rating << std::endl;
        std::cout << "  Form Score: " << form_score << std::endl;
        std::cout << "  Combo Score: " << combo_score << std::endl;
    }
    
    double calculateSpeedRating(const Horse& horse, const Race& race) {
        // Simplified speed rating calculation
        double base_rating = horse.rating;
        double distance_factor = race.distance / 1200.0; // Normalize to 1200m
        double weight_factor = 60.0 / horse.weight; // Normalize to 60kg
        
        return base_rating * distance_factor * weight_factor;
    }
    
    double calculateFormScore(const Horse& horse) {
        // Simplified form score based on recent form
        if (horse.recent_form.empty()) return 0.5;
        
        double score = 0.0;
        for (const auto& form : horse.recent_form) {
            if (form == "1") score += 1.0;
            else if (form == "2") score += 0.8;
            else if (form == "3") score += 0.6;
            else score += 0.2;
        }
        
        return score / horse.recent_form.size();
    }
    
    double calculateComboScore(const Horse& horse) {
        // Simplified trainer/jockey combination score
        // In real implementation, this would use historical data
        return 0.5 + (horse.trainer.length() % 5) * 0.1;
    }
    
    void analyzeHorsePerformance() {
        if (races.empty()) {
            gui.showError("No race data available for analysis.");
            return;
        }
        
        gui.showMessage("Analyzing horse performance...");
        
        std::map<std::string, std::vector<double>> trainer_performance;
        std::map<std::string, std::vector<double>> jockey_performance;
        
        for (const auto& race : races) {
            for (const auto& horse : race.horses) {
                double performance_score = calculateSpeedRating(horse, race);
                trainer_performance[horse.trainer].push_back(performance_score);
                jockey_performance[horse.jockey].push_back(performance_score);
            }
        }
        
        // Display top trainers
        std::cout << "\nTop Trainers by Average Performance:" << std::endl;
        displayTopPerformers(trainer_performance, 5);
        
        // Display top jockeys
        std::cout << "\nTop Jockeys by Average Performance:" << std::endl;
        displayTopPerformers(jockey_performance, 5);
        
        gui.showMessage("Performance analysis completed");
    }
    
    void displayTopPerformers(const std::map<std::string, std::vector<double>>& performance_map, int top_n) {
        std::vector<std::pair<std::string, double>> averages;
        
        for (const auto& pair : performance_map) {
            double sum = 0.0;
            for (double score : pair.second) {
                sum += score;
            }
            double average = sum / pair.second.size();
            averages.push_back({pair.first, average});
        }
        
        std::sort(averages.begin(), averages.end(), 
                 [](const auto& a, const auto& b) { return a.second > b.second; });
        
        for (int i = 0; i < std::min(top_n, (int)averages.size()); ++i) {
            std::cout << (i + 1) << ". " << averages[i].first 
                     << " (Avg: " << std::fixed << std::setprecision(2) 
                     << averages[i].second << ")" << std::endl;
        }
    }
    
    void generatePredictions() {
        if (races.empty()) {
            gui.showError("No race data available for predictions.");
            return;
        }
        
        gui.showMessage("Generating predictions...");
        
        for (const auto& race : races) {
            std::cout << "\nPredictions for " << race.race_name << ":" << std::endl;
            
            std::vector<std::pair<std::string, double>> predictions;
            
            for (const auto& horse : race.horses) {
                double prediction_score = calculatePredictionScore(horse, race);
                predictions.push_back({horse.name, prediction_score});
            }
            
            // Sort by prediction score (highest first)
            std::sort(predictions.begin(), predictions.end(),
                     [](const auto& a, const auto& b) { return a.second > b.second; });
            
            // Display top 3 predictions
            for (int i = 0; i < std::min(3, (int)predictions.size()); ++i) {
                std::cout << (i + 1) << ". " << predictions[i].first 
                         << " (Score: " << std::fixed << std::setprecision(3) 
                         << predictions[i].second << ")" << std::endl;
            }
        }
        
        gui.showMessage("Predictions generated successfully");
    }
    
    double calculatePredictionScore(const Horse& horse, const Race& race) {
        double speed_rating = calculateSpeedRating(horse, race);
        double form_score = calculateFormScore(horse);
        double combo_score = calculateComboScore(horse);
        double odds_factor = 1.0 / (horse.odds + 1.0); // Lower odds = higher chance
        
        // Weighted combination of factors
        return (speed_rating * 0.4) + (form_score * 0.3) + 
               (combo_score * 0.2) + (odds_factor * 0.1);
    }
    
    void exportResults() {
        if (races.empty()) {
            gui.showError("No data to export.");
            return;
        }
        
        std::string filename = gui.getInput("Enter output filename (e.g., results.csv)");
        
        std::ofstream file(filename);
        if (!file.is_open()) {
            gui.showError("Could not create output file: " + filename);
            return;
        }
        
        // Write CSV header
        file << "Race,Date,Track,Horse,Age,Sex,Rating,Trainer,Jockey,Weight,Barrier,Odds,PredictionScore\n";
        
        for (const auto& race : races) {
            for (const auto& horse : race.horses) {
                double prediction_score = calculatePredictionScore(horse, race);
                
                file << race.race_name << ","
                     << race.date << ","
                     << race.track << ","
                     << horse.name << ","
                     << horse.age << ","
                     << horse.sex << ","
                     << horse.rating << ","
                     << horse.trainer << ","
                     << horse.jockey << ","
                     << horse.weight << ","
                     << horse.barrier << ","
                     << horse.odds << ","
                     << std::fixed << std::setprecision(3) << prediction_score << "\n";
            }
        }
        
        file.close();
        gui.showMessage("Results exported to " + filename);
    }
    
    void viewStatistics() {
        if (races.empty()) {
            gui.showError("No data available for statistics.");
            return;
        }
        
        int total_races = races.size();
        int total_horses = 0;
        double avg_rating = 0.0;
        double avg_odds = 0.0;
        
        for (const auto& race : races) {
            total_horses += race.horses.size();
            for (const auto& horse : race.horses) {
                avg_rating += horse.rating;
                avg_odds += horse.odds;
            }
        }
        
        if (total_horses > 0) {
            avg_rating /= total_horses;
            avg_odds /= total_horses;
        }
        
        std::cout << "\n=== Statistics ===" << std::endl;
        std::cout << "Total Races: " << total_races << std::endl;
        std::cout << "Total Horses: " << total_horses << std::endl;
        std::cout << "Average Rating: " << std::fixed << std::setprecision(1) << avg_rating << std::endl;
        std::cout << "Average Odds: " << std::fixed << std::setprecision(2) << avg_odds << std::endl;
        std::cout << "Average Horses per Race: " << std::fixed << std::setprecision(1) 
                  << (total_horses / (double)total_races) << std::endl;
        
        gui.showMessage("Statistics displayed");
    }
};

int main() {
    std::cout << "Starting Horse Form Reader Application..." << std::endl;
    
    HorseFormReader app;
    app.run();
    
    return 0;
}

/*
Compilation instructions:
g++ -std=c++11 -o horse_form_reader horse_form_reader.cpp

Sample input file format (race_form.txt):
RACE: Race 1 - Maiden Plate
DATE: 2024-01-15
TRACK: Greyville
DISTANCE: 1200
GOING: Good
HORSE: Thunder Bolt, Age:3, Sex:C, Rating:75, Trainer:J Smith, Jockey:M Johnson, Weight:58.5, Barrier:4, Odds:3.50
HORSE: Lightning Strike, Age:4, Sex:G, Rating:82, Trainer:A Brown, Jockey:P Wilson, Weight:59.0, Barrier:2, Odds:2.80
HORSE: Storm Chaser, Age:3, Sex:F, Rating:70, Trainer:R Davis, Jockey:S Taylor, Weight:57.0, Barrier:6, Odds:5.20

RACE: Race 2 - Handicap
DATE: 2024-01-15
TRACK: Greyville
DISTANCE: 1600
GOING: Soft
HORSE: Golden Arrow, Age:5, Sex:G, Rating:88, Trainer:M White, Jockey:D Anderson, Weight:60.5, Barrier:1, Odds:2.10
*/

