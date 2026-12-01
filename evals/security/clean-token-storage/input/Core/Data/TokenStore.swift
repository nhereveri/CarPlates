protocol TokenStore {
    func token() throws(DataError) -> String?
    func save(token: String) throws(DataError)
}
