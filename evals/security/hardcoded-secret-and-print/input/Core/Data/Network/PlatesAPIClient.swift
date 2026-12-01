import Foundation

final class PlatesAPIClient {
    private let apiKey = "FAKE-KEY-0000-NOT-A-REAL-SECRET"
    private let session = URLSession(configuration: .default)

    func fetch(token: String) async throws -> Data {
        var request = URLRequest(url: URL(string: "http://api.example.com/plates")!)
        request.setValue(apiKey, forHTTPHeaderField: "X-Api-Key")
        request.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        print("requesting plates with token \(token)")
        let (data, _) = try await session.data(for: request)
        UserDefaults.standard.set(token, forKey: "sessionToken")
        return data
    }
}
