protocol PlatesRepository {
    func fetchPlates() async throws(DomainError) -> [PlateEntity]
}
