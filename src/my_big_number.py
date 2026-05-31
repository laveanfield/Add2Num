from utils.logger import get_logger
 
logger = get_logger(__name__)

class MyBigNumber:
    def sum(self, stn1: str, stn2: str) -> str:
        result = []
        carry = 0
        i, j = len(stn1) - 1, len(stn2) - 1
        step = 1

        while i >= 0 or j >= 0 or carry:
            d1 = int(stn1[i]) if i >= 0 else 0
            d2 = int(stn2[j]) if j >= 0 else 0

            carry_in = carry
            digit_sum = d1 + d2 + carry_in

            result.append(str(digit_sum % 10))
            carry = digit_sum // 10

            logger.debug(
                "step %d: %d + %d + carry(%d) = %d (carry %d)",
                step, d1, d2, carry_in, digit_sum, carry
            )

            i -= 1
            j -= 1
            step += 1

        final_result = ''.join(reversed(result))

        logger.info("Final result: '%s' + '%s' = '%s'", stn1, stn2, final_result)

        return final_result
