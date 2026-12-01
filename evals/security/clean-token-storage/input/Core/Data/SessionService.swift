final class SessionService {
    private let tokenStore: TokenStore

    init(tokenStore: TokenStore) {
        self.tokenStore = tokenStore
    }

    func isSignedIn() -> Bool {
        do {
            return try tokenStore.token() != nil
        } catch {
            debugPrint("token lookup failed")
            return false
        }
    }
}
