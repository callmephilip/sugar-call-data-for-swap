# Sugar Call Data for Swap

A CLI tool to generate swap transaction data using the Sugar SDK from Velodrome Finance.

## Prereqs

- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Usage

You can run this tool directly using `uvx` without installing it locally:

```bash
uvx --refresh --from git+https://github.com/callmephilip/sugar-call-data-for-swap app --chain_id 10 --from_token_address 0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85 --to_token_address 0x9560e827aF36c94D2Ac33a39bCE1Fe78631088Db --account 0x1e7A6B63F98484514610A9F0D5b399d4F7a9b1dA --amount 10000000 --slippage 0.01
```

### Parameters

- `--chain_id`: The blockchain chain ID (required)
- `--from_token_address`: Address of the token to swap from (required)
- `--to_token_address`: Address of the token to swap to (required)
- `--account`: Account address performing the swap (required)
- `--amount`: Amount to swap in the smallest unit of the from token (required)
- `--slippage`: Slippage tolerance as a decimal (optional, default: 0.01)

### Environment Variables

Make sure to set the appropriate RPC URI environment variable for your chain. For example, for Optimism (chain ID 10):

```bash
export SUGAR_RPC_URI_10="https://lb.drpc.org/ogrpc?network=optimism&dkey=YOUR_API_KEY"
```

### Output

The tool outputs JSON containing:
- `commands`: Array of command bytes for the swap transaction
- `inputs`: Array of input data in hex format
- `minAmountOut`: int

## Development

To install for local development:

```bash
uv pip install -e .
```

Then run:

```bash
app --help
```