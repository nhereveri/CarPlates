import Foundation

class PlateFormatter {
    // formats a plate
    func format(number: String, country: String, region: String, year: Int, isElectric: Bool) -> String {
        let parts = number.split(separator: "-")
        let first = parts.first!
        return "\(country)\(region) \(first) \(year) \(isElectric)"
    }
}
