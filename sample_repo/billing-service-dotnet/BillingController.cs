using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Authorization;
using Microsoft.EntityFrameworkCore;

namespace BillingService.Controllers
{
    public class BillingDbContext : DbContext
    {
    }

    /// <summary>
    /// Handles merchant invoicing and settlement ledger persistence.
    /// </summary>
    [ApiController]
    [Route("api/billing")]
    public class BillingController : ControllerBase
    {
        private readonly BillingDbContext _db;

        public BillingController(BillingDbContext db)
        {
            _db = db;
        }

        [HttpPost("invoice")]
        [Authorize(Roles = "BillingAdmin")]
        public IActionResult GenerateInvoice(string merchantId, decimal amount)
        {
            if (amount <= 0)
            {
                return BadRequest("Invoice amount must be positive");
            }
            _db.SaveChanges();
            return Ok();
        }
    }
}
