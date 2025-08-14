import argparse, asyncio
from json import dumps
from sugar import get_async_chain
from sugar.swap import setup_planner
from sugar.helpers import apply_slippage

def parse_args():
    parser = argparse.ArgumentParser(description="Generate swap transaction data")
    parser.add_argument("--chain_id", required=True, help="Chain ID")
    parser.add_argument("--from_token_address", required=True, help="From token address")
    parser.add_argument("--to_token_address", required=True, help="To token address")
    parser.add_argument("--account", required=True, help="Account address")
    parser.add_argument("--amount", required=True, type=int, help="Amount to swap")
    parser.add_argument("--slippage", type=float, default=0.01, help="Slippage tolerance (default: 0.01)")
    return parser.parse_args()


async def main_async():
    args = parse_args()
    
    async with get_async_chain(chain_id=args.chain_id) as chain:
        from_token, to_token = await chain.get_token(args.from_token_address), await chain.get_token(args.to_token_address)
        prices = await chain.get_prices(await chain.get_all_tokens())
        from_token_price = next((price for price in prices if price.token == from_token), None)
        to_token_price = next((price for price in prices if price.token == to_token), None)
        assert from_token_price is not None, f"Price for {from_token.address} not found"
        assert to_token_price is not None, f"Price for {to_token.address} not found"
        quote = await chain.get_quote(from_token=from_token, to_token=to_token, amount=args.amount)
        pi = quote.get_price_impact(from_token_price, to_token_price)
        assert quote is not None, "Quote not found"
        planner = setup_planner(quote=quote, slippage=args.slippage, account=args.account, router_address=chain.settings.swapper_contract_addr)
        
        pretty_inputs = []
        for _, input_data in enumerate(planner.inputs):
            assert isinstance(input_data, bytes)
            pretty_inputs.append(f"0x{input_data.hex()}")

        print(dumps({
            "commands": planner.commands,
            "inputs": pretty_inputs,
            "minAmountOut": apply_slippage(quote.amount_out, args.slippage),
            "priceImpact": pi,
        }))


def main():
    asyncio.run(main_async())


if __name__ == "__main__":
    main()