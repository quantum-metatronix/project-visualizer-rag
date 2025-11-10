# Smart Contract Examples and Web3 Resources

This project contains a collection of smart contract examples demonstrating various Web3 concepts and blockchain development patterns.

## Smart Contracts Included

### 1. SimpleStorage
A basic storage contract demonstrating:
- State variables
- Access control with modifiers
- Events
- Owner-only functions

### 2. SimpleToken (ERC20-like)
A basic token contract implementing:
- Token transfers
- Allowance mechanism
- Balance tracking
- Standard ERC20 events

### 3. MultiSigWallet
A multi-signature wallet contract featuring:
- Multiple owners
- Transaction proposals
- Confirmation requirements
- Secure execution

### 4. Voting
A simple voting contract with:
- Candidate management
- Vote tracking
- Voter verification
- Event logging

### 5. SimpleAuction
An auction contract implementing:
- Bidding mechanism
- Automatic refunds
- Time-based ending
- Winner determination

### 6. SimpleNFT (ERC721-like)
A basic NFT contract with:
- Token minting
- Ownership tracking
- Transfer approvals
- Metadata support

## Getting Started

### Prerequisites
- Node.js and npm
- Hardhat or Truffle
- MetaMask wallet
- Test ETH (for testnets)

### Installation

1. Clone this repository
```bash
git clone <repository-url>
cd blockchain_web3_project
```

2. Install dependencies
```bash
npm install
```

3. Install Hardhat (recommended)
```bash
npm install --save-dev hardhat
npx hardhat
```

### Compilation

Compile the smart contracts:
```bash
npx hardhat compile
```

### Testing

Create test files in the `test/` directory and run:
```bash
npx hardhat test
```

### Deployment

1. Configure your network in `hardhat.config.js`
2. Deploy to local network:
```bash
npx hardhat run scripts/deploy.js --network localhost
```

3. Deploy to testnet:
```bash
npx hardhat run scripts/deploy.js --network goerli
```

## Smart Contract Explanations

### SimpleStorage Contract
```solidity
// Basic storage with access control
contract SimpleStorage {
    uint256 private storedData;
    address public owner;
    
    function set(uint256 x) public {
        storedData = x;
    }
    
    function get() public view returns (uint256) {
        return storedData;
    }
}
```

**Key Concepts:**
- State variables
- Public vs private visibility
- View functions
- Access modifiers

### ERC20 Token Contract
```solidity
// Standard token functionality
function transfer(address _to, uint256 _value) public returns (bool) {
    require(balanceOf[msg.sender] >= _value, "Insufficient balance");
    balanceOf[msg.sender] -= _value;
    balanceOf[_to] += _value;
    emit Transfer(msg.sender, _to, _value);
    return true;
}
```

**Key Concepts:**
- Token standards
- Balance tracking
- Transfer mechanisms
- Event emission

### Multi-Signature Wallet
```solidity
// Require multiple confirmations for transactions
modifier onlyOwner() {
    require(isOwner[msg.sender], "Not owner");
    _;
}

function confirmTransaction(uint256 _txIndex) public onlyOwner {
    // Confirmation logic
}
```

**Key Concepts:**
- Multi-signature security
- Transaction proposals
- Confirmation thresholds
- Secure execution

## Web3 Integration Examples

### Frontend Integration with Web3.js

```javascript
// Connect to MetaMask
if (typeof window.ethereum !== 'undefined') {
    const web3 = new Web3(window.ethereum);
    await window.ethereum.request({ method: 'eth_requestAccounts' });
}

// Contract interaction
const contract = new web3.eth.Contract(ABI, contractAddress);
const result = await contract.methods.get().call();
```

### Frontend Integration with Ethers.js

```javascript
// Connect to provider
const provider = new ethers.providers.Web3Provider(window.ethereum);
const signer = provider.getSigner();

// Contract interaction
const contract = new ethers.Contract(contractAddress, ABI, signer);
const tx = await contract.set(42);
await tx.wait();
```

## Security Best Practices

1. **Access Control**: Use modifiers to restrict function access
2. **Input Validation**: Always validate inputs with `require` statements
3. **Reentrancy Protection**: Use checks-effects-interactions pattern
4. **Integer Overflow**: Use SafeMath or Solidity 0.8+ built-in protection
5. **Gas Optimization**: Minimize storage operations and loops

## Testing Examples

### Hardhat Test Example
```javascript
const { expect } = require("chai");

describe("SimpleStorage", function () {
    it("Should store and retrieve values", async function () {
        const SimpleStorage = await ethers.getContractFactory("SimpleStorage");
        const simpleStorage = await SimpleStorage.deploy();
        
        await simpleStorage.set(42);
        expect(await simpleStorage.get()).to.equal(42);
    });
});
```

## Deployment Scripts

### Basic Deployment Script
```javascript
async function main() {
    const SimpleStorage = await ethers.getContractFactory("SimpleStorage");
    const simpleStorage = await SimpleStorage.deploy();
    
    console.log("SimpleStorage deployed to:", simpleStorage.address);
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
```

## Network Configuration

### Hardhat Config Example
```javascript
module.exports = {
    solidity: "0.8.19",
    networks: {
        goerli: {
            url: `https://goerli.infura.io/v3/${INFURA_PROJECT_ID}`,
            accounts: [PRIVATE_KEY]
        }
    }
};
```

## Gas Optimization Tips

1. Use `uint256` instead of smaller integers
2. Pack struct variables efficiently
3. Use `external` instead of `public` for functions called externally only
4. Avoid loops in functions that modify state
5. Use events instead of storing data when possible

## Common Patterns

### Factory Pattern
```solidity
contract TokenFactory {
    address[] public tokens;
    
    function createToken(string memory name) public {
        SimpleToken token = new SimpleToken(1000000);
        tokens.push(address(token));
    }
}
```

### Proxy Pattern
```solidity
contract Proxy {
    address public implementation;
    
    function upgrade(address newImplementation) external {
        implementation = newImplementation;
    }
}
```

## Resources

- [Solidity Documentation](https://docs.soliditylang.org/)
- [OpenZeppelin Contracts](https://openzeppelin.com/contracts/)
- [Hardhat Documentation](https://hardhat.org/docs)
- [Ethers.js Documentation](https://docs.ethers.io/)
- [Web3.js Documentation](https://web3js.readthedocs.io/)

## License

MIT License - see LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new contracts
4. Submit a pull request

## Support

For questions and support, please open an issue in the repository or contact the development team.

