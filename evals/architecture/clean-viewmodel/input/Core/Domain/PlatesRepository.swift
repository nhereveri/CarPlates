protocol PlatesRepository {
    func fetchPlates() async throws(DataError) -> [PlateEntity]
}
