/**
 * Optional scope for /api/metadata/departments and related lists.
 * Kisumu deployment: county catalog (remarks / parent ministry). Includes legacy Machakos
 * seed patterns so a DB cloned from Machakos still matches until ministries are relabeled.
 *
 * METADATA_ORG_SCOPE:
 *   - unset — county catalog only (Kisumu + legacy Machakos seed rows)
 *   - "all" or "" — no extra filter (national / mixed catalog)
 *   - any other value (e.g. "kisumu", "machakos") — same county filter (non-all)
 */
/** If env var is unset, use county-scoped metadata. Explicit `all` or empty string = no filter. */
const rawScope = process.env.METADATA_ORG_SCOPE;
const METADATA_ORG_SCOPE = rawScope === undefined
    ? 'kisumu'
    : String(rawScope).trim().toLowerCase();

function isMachakosMetadataScope() {
    return METADATA_ORG_SCOPE !== '' && METADATA_ORG_SCOPE !== 'all';
}

/**
 * SQL boolean expression (no leading AND) for PostgreSQL: filter `departments` alias `deptAlias`
 * with ministries join alias `ministryAlias` (LEFT JOIN so ministry may be null).
 */
function sqlMachakosDepartmentPredicate(deptAlias = 'd', ministryAlias = 'm') {
    if (!isMachakosMetadataScope()) {
        return 'TRUE';
    }
    return `(
        COALESCE(${deptAlias}.remarks, '') ILIKE '%machakos_county%'
        OR COALESCE(${deptAlias}.remarks, '') ILIKE '%kisumu_county%'
        OR (${ministryAlias}."ministryId" IS NOT NULL AND ${ministryAlias}.name IN ('Machakos County Executive', 'Kisumu County Executive'))
    )`;
}

/**
 * Same filter for MySQL routes (LIKE; ministryId unquoted).
 */
function sqlCountyDepartmentPredicateMysql(deptAlias = 'd', ministryAlias = 'm') {
    if (!isMachakosMetadataScope()) {
        return 'TRUE';
    }
    return `(
        COALESCE(${deptAlias}.remarks, '') LIKE '%machakos_county%'
        OR COALESCE(${deptAlias}.remarks, '') LIKE '%kisumu_county%'
        OR (${ministryAlias}.ministryId IS NOT NULL AND ${ministryAlias}.name IN ('Machakos County Executive', 'Kisumu County Executive'))
    )`;
}

module.exports = {
    METADATA_ORG_SCOPE,
    isMachakosMetadataScope,
    sqlMachakosDepartmentPredicate,
    sqlCountyDepartmentPredicateMysql,
};
