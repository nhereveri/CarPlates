import SwiftUI

@Observable
final class PlatesViewModel {
    var isLoading = false
    var errorMessage: String?
    var plates: [String] = []
    var rowColor = Color.red

    func load() async {
        isLoading = true
        guard let url = URL(string: "https://api.example.com/plates") else { return }
        let result = try? await URLSession.shared.data(from: url)
        plates = String(decoding: result?.0 ?? Data(), as: UTF8.self).split(separator: ",").map(String.init)
        isLoading = false
    }
}
