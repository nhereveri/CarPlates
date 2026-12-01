import Foundation
import Observation

@Observable
final class PlatesViewModel {
    private(set) var state: PlatesState = .idle
    private let repository: PlatesRepository

    init(repository: PlatesRepository) {
        self.repository = repository
    }

    func load() async {
        state = .loading
        do {
            let entities = try await repository.fetchPlates()
            state = .loaded(entities.map(PlatePresentation.init(entity:)))
        } catch {
            state = .error(String(localized: "plates.error.load"))
        }
    }
}
