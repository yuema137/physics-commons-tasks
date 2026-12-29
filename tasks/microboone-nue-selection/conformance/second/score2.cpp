// Second, independent implementation of SCORING.md (microboone-nue-selection, scoring 1.0).
// Written from the text alone. C++17, standard library only.
//   score2 constants.json vectors.json                              check the conformance vectors
//   score2 constants.json score truth.csv RUN_DIR [W_full [X]]      evaluate one run directory
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <iterator>
#include <map>
#include <memory>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using std::string;
using std::vector;

[[noreturn]] static void fail(const string& m) { throw std::runtime_error(m); }

static string slurp(const string& path) {
    std::ifstream f(path, std::ios::binary);
    if (!f) fail("cannot read " + path);
    return string(std::istreambuf_iterator<char>(f), std::istreambuf_iterator<char>());
}

// ---------------------------------------------------------------- SHA-256
static std::array<uint8_t, 32> sha256(const string& in) {
    static const uint32_t k[64] = {
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
        0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
        0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
        0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
        0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
        0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
        0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
        0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};
    uint32_t h[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
    string m = in;
    const uint64_t bits = uint64_t(in.size()) * 8;
    m.push_back(char(0x80));
    while (m.size() % 64 != 56) m.push_back('\0');
    for (int i = 7; i >= 0; --i) m.push_back(char(bits >> (8 * i)));
    auto rot = [](uint32_t x, int n) { return (x >> n) | (x << (32 - n)); };
    for (size_t p = 0; p < m.size(); p += 64) {
        uint32_t w[64];
        for (int i = 0; i < 16; ++i) {
            w[i] = 0;
            for (int j = 0; j < 4; ++j) w[i] = (w[i] << 8) | uint8_t(m[p + 4 * i + j]);
        }
        for (int i = 16; i < 64; ++i) {
            const uint32_t s0 = rot(w[i - 15], 7) ^ rot(w[i - 15], 18) ^ (w[i - 15] >> 3);
            const uint32_t s1 = rot(w[i - 2], 17) ^ rot(w[i - 2], 19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16] + s0 + w[i - 7] + s1;
        }
        uint32_t v[8];
        std::copy(h, h + 8, v);
        for (int i = 0; i < 64; ++i) {
            const uint32_t s1 = rot(v[4], 6) ^ rot(v[4], 11) ^ rot(v[4], 25);
            const uint32_t ch = (v[4] & v[5]) ^ (~v[4] & v[6]);
            const uint32_t t1 = v[7] + s1 + ch + k[i] + w[i];
            const uint32_t s0 = rot(v[0], 2) ^ rot(v[0], 13) ^ rot(v[0], 22);
            const uint32_t maj = (v[0] & v[1]) ^ (v[0] & v[2]) ^ (v[1] & v[2]);
            for (int j = 7; j > 0; --j) v[j] = v[j - 1];
            v[4] += t1;
            v[0] = t1 + s0 + maj;
        }
        for (int i = 0; i < 8; ++i) h[i] += v[i];
    }
    std::array<uint8_t, 32> out{};
    for (int i = 0; i < 32; ++i) out[i] = uint8_t(h[i / 4] >> (24 - 8 * (i % 4)));
    return out;
}

static string hex(const std::array<uint8_t, 32>& d, int bytes) {
    string s;
    char b[3];
    for (int i = 0; i < bytes; ++i) {
        std::snprintf(b, sizeof b, "%02x", d[i]);
        s += b;
    }
    return s;
}

static uint64_t first8(const string& text) {
    const auto d = sha256(text);
    uint64_t h = 0;
    for (int i = 0; i < 8; ++i) h = (h << 8) | d[i];
    return h;
}

// ---------------------------------------------------------------- JSON
struct Json {
    enum Type { Null, Bool, Num, Str, Arr, Obj } type = Null;
    bool b = false;
    string s;  // text of a string, or the literal of a number
    vector<Json> a;
    vector<std::pair<string, Json>> o;

    const Json& operator[](const string& k) const {
        if (type == Obj)
            for (const auto& p : o)
                if (p.first == k) return p.second;
        fail("JSON: no key " + k);
    }
    const Json& operator[](size_t i) const {
        if (type != Arr || i >= a.size()) fail("JSON: bad list index");
        return a[i];
    }
    double num() const {  // numbers may be given as JSON numbers or as decimal texts
        if (type != Num && type != Str) fail("JSON: number expected");
        char* e = nullptr;
        const double v = std::strtod(s.c_str(), &e);
        if (s.empty() || *e) fail("JSON: bad number " + s);
        return v;
    }
    long long integer() const {
        if (type != Num) fail("JSON: integer expected");
        char* e = nullptr;
        const long long v = std::strtoll(s.c_str(), &e, 10);
        if (*e) fail("JSON: integer expected, got " + s);
        return v;
    }
    const string& text() const {
        if (type != Str) fail("JSON: text expected");
        return s;
    }
};

class JsonReader {
    const string& t;
    size_t p = 0;
    void ws() { while (p < t.size() && (t[p] == ' ' || t[p] == '\n' || t[p] == '\r' || t[p] == '\t')) ++p; }
    char peek() const { if (p >= t.size()) fail("JSON: unexpected end"); return t[p]; }
    void expect(char c) { if (peek() != c) fail(string("JSON: expected ") + c); ++p; }
    unsigned hex4() {
        unsigned v = 0;
        for (int i = 0; i < 4; ++i, ++p) {
            const char c = peek();
            v = v * 16 + unsigned(c >= '0' && c <= '9' ? c - '0' : c >= 'a' && c <= 'f' ? c - 'a' + 10
                                : c >= 'A' && c <= 'F' ? c - 'A' + 10 : (fail("JSON: bad \\u"), 0));
        }
        return v;
    }
    string str() {
        expect('"');
        string r;
        while (peek() != '"') {
            char c = t[p++];
            if (c != '\\') { r += c; continue; }
            c = peek(); ++p;
            switch (c) {
                case 'n': r += '\n'; break;
                case 't': r += '\t'; break;
                case 'r': r += '\r'; break;
                case 'b': r += '\b'; break;
                case 'f': r += '\f'; break;
                case '"': case '\\': case '/': r += c; break;
                case 'u': {
                    unsigned u = hex4();
                    if (u >= 0xD800 && u < 0xDC00) {
                        expect('\\'); expect('u');
                        u = 0x10000 + ((u - 0xD800) << 10) + (hex4() - 0xDC00);
                    }
                    if (u < 0x80) r += char(u);
                    else if (u < 0x800) { r += char(0xC0 | u >> 6); r += char(0x80 | (u & 63)); }
                    else if (u < 0x10000) { r += char(0xE0 | u >> 12); r += char(0x80 | (u >> 6 & 63)); r += char(0x80 | (u & 63)); }
                    else { r += char(0xF0 | u >> 18); r += char(0x80 | (u >> 12 & 63)); r += char(0x80 | (u >> 6 & 63)); r += char(0x80 | (u & 63)); }
                    break;
                }
                default: fail("JSON: bad escape");
            }
        }
        ++p;
        return r;
    }
    Json value() {
        ws();
        Json j;
        const char c = peek();
        if (c == '{') {
            j.type = Json::Obj; ++p; ws();
            if (peek() == '}') { ++p; return j; }
            for (;;) {
                ws();
                string k = str();
                ws(); expect(':');
                j.o.emplace_back(std::move(k), value());
                ws();
                if (peek() == ',') { ++p; continue; }
                expect('}');
                return j;
            }
        }
        if (c == '[') {
            j.type = Json::Arr; ++p; ws();
            if (peek() == ']') { ++p; return j; }
            for (;;) {
                j.a.push_back(value());
                ws();
                if (peek() == ',') { ++p; continue; }
                expect(']');
                return j;
            }
        }
        if (c == '"') { j.type = Json::Str; j.s = str(); return j; }
        if (t.compare(p, 4, "null") == 0) { p += 4; return j; }
        if (t.compare(p, 4, "true") == 0) { p += 4; j.type = Json::Bool; j.b = true; return j; }
        if (t.compare(p, 5, "false") == 0) { p += 5; j.type = Json::Bool; return j; }
        const size_t q = p;
        while (p < t.size() && (std::isdigit((unsigned char)t[p]) || t[p] == '-' || t[p] == '+' || t[p] == '.' || t[p] == 'e' || t[p] == 'E')) ++p;
        if (p == q) fail("JSON: unexpected character");
        j.type = Json::Num;
        j.s = t.substr(q, p - q);
        return j;
    }
public:
    explicit JsonReader(const string& text) : t(text) {}
    Json read() { Json j = value(); ws(); if (p != t.size()) fail("JSON: text after the end"); return j; }
};

// ---------------------------------------------------------------- constants (section 1)
constexpr int NBIN = 81, NK = 40, NGROUP = 100, LOW_BINS = 12;

struct Constants {
    double T_K[NK], ell[NBIN] = {}, T = 0;
    double W_full, N_full, X, D, O, O_low, eps_ref, S_ref, T_ref, f;
};

static Constants read_constants(const Json& j) {
    Constants c;
    const Json& t = j["true_nue_per_bin"];
    if (t.a.size() != NK) fail("constants: 40 signal bins expected");
    for (int k = 0; k < NK; ++k) c.T += c.T_K[k] = t[size_t(k)].num();
    const Json& l = j["excess_weight_per_50MeV"];
    if (l.a.size() > NBIN) fail("constants: too many excess weights");
    for (size_t i = 0; i < l.a.size(); ++i) c.ell[i] = l[i].num();
    c.W_full = j["inclusive_weight_full"].num();
    c.N_full = j["inclusive_events_full"].num();
    c.X = j["beam_off_events"].num();
    c.D = j["dirt"].num();
    c.O = j["beam_off_all"].num();
    c.O_low = j["beam_off_low"].num();
    c.eps_ref = j["ref_efficiency"].num();
    c.S_ref = j["ref_excess"].num();
    c.T_ref = j["ref_total"].num();
    c.f = j["f"].num();
    return c;
}

static int K_of(int j) { return j < 4 ? 0 : j == 80 ? 39 : j / 2 - 1; }

// ---------------------------------------------------------------- counts and scores (sections 5 to 8)
struct Signal { long long n[NBIN] = {}, s[NBIN] = {}, l[NBIN] = {}; };

struct Counts {
    vector<Signal> groups = vector<Signal>(NGROUP);
    long long b = 0, b_low = 0, c = 0, c_low = 0, n_inc = 0, n_cos = 0, k2 = 0, n2 = 0;
    Signal total() const {
        Signal t;
        for (const auto& g : groups)
            for (int j = 0; j < NBIN; ++j) { t.n[j] += g.n[j]; t.s[j] += g.s[j]; t.l[j] += g.l[j]; }
        return t;
    }
};

struct Weighted { double selected = 0, S = 0, N = 0; };  // selected = eps * T

static Weighted weigh(const Constants& C, const Signal& g) {
    long long nK[NK] = {};
    for (int j = 0; j < NBIN; ++j) nK[K_of(j)] += g.n[j];
    Weighted w;
    for (int j = 0; j < NBIN; ++j) {
        const int k = K_of(j);
        if (nK[k] == 0) continue;
        const double v = C.T_K[k] / double(nK[k]);
        w.selected += double(g.s[j]) * v;
        if (j < LOW_BINS) {
            w.S += C.ell[j] * double(g.l[j]) * v;
            w.N += double(g.s[j]) * v;
        } else {
            w.N += double(g.l[j]) * v;
        }
    }
    return w;
}

struct Weights { double w, x; };
static Weights split_weights(const Constants& C, long long n_inc, long long n_cos) {
    if (n_inc == 0 || n_cos == 0) fail("a split without inclusive or cosmic-only events has no result");
    return {C.W_full * C.N_full / double(n_inc), C.X / double(n_cos)};
}

struct Eff { double eps, P, M; };
static Eff score_M(const Constants& C, const Weights& W, double selected, double b, double c) {
    const double eps = selected / C.T;
    const double a = std::max(1.0, eps / C.eps_ref);
    const double P = selected / (selected + W.w * b + (C.D + C.O) * a + W.x * c);
    return {eps, P, eps * P};
}

static double score_F(const Constants& C, const Weights& W, const Weighted& v, double b_low, double c_low, double f) {
    const double a = std::max(1.0, v.S / C.S_ref);
    const double B = v.N + W.w * b_low + (C.D + C.O_low) * a + W.x * c_low;
    const double num = v.S * v.S / (B + (f * B) * (f * B));
    const double den = C.S_ref * C.S_ref / (C.T_ref + (f * C.T_ref) * (f * C.T_ref));
    return num / den;
}

// Equivalent exposure; false if no exposure is enough (null)
static bool equivalent_exposure(const Constants& C, double F, double& E) {
    const double g = C.f * C.f * C.T_ref, den = 1 + g - g * F;
    if (!(den > 0)) return false;
    E = F / den;
    return true;
}

// Solution u of sum_{i<=n} exp(-u) u^i / i! = 0.05
static double poisson_limit(long long n) {
    static std::map<long long, double> memo;
    const auto it = memo.find(n);
    if (it != memo.end()) return it->second;
    auto cdf = [n](double u) {
        double term = 1, sum = 1;  // relative to the term i = n; u > n makes the terms fall
        for (long long i = n; i > 0 && term > 1e-20 * sum; --i) { term *= double(i) / u; sum += term; }
        return sum * std::exp(-u + double(n) * std::log(u) - std::lgamma(double(n) + 1));
    };
    double lo = std::max(double(n), 1e-3), hi = double(n) + 10 * std::sqrt(double(n) + 1) + 10;
    for (int i = 0; i < 200; ++i) {
        const double mid = lo + (hi - lo) / 2;
        (cdf(mid) > 0.05 ? lo : hi) = mid;
    }
    return memo[n] = lo + (hi - lo) / 2;
}

struct Shift { double M, F; long long c; };
struct Result {
    long long b, b_low, c, c_low, k1, n1, k2, n2;
    double eff, purity, M, F, F_f0, F_f01, S, N, sigma_M, sigma_F, bound_M, bound_F, exposure, z;
    bool has_exposure = false;
    bool has_shifts = false;
    Shift shifts[3];
};

static Result evaluate(const Constants& C, const Counts& n) {
    const Weights W = split_weights(C, n.n_inc, n.n_cos);
    const Signal tot = n.total();
    const Weighted v = weigh(C, tot);
    Result r{};
    r.b = n.b; r.b_low = n.b_low; r.c = n.c; r.c_low = n.c_low; r.k2 = n.k2; r.n2 = n.n2;
    for (int j = 0; j < NBIN; ++j) { r.k1 += tot.s[j]; r.n1 += tot.n[j]; }
    if (r.n1 == 0) fail("a split without signal events has no result");
    const double b = double(n.b), bl = double(n.b_low), c = double(n.c), cl = double(n.c_low);
    const Eff e = score_M(C, W, v.selected, b, c);
    r.eff = e.eps; r.purity = e.P; r.M = e.M;
    r.S = v.S; r.N = v.N;
    r.F = score_F(C, W, v, bl, cl, C.f);
    r.F_f0 = score_F(C, W, v, bl, cl, 0.0);
    r.F_f01 = score_F(C, W, v, bl, cl, 0.1);

    // delete-one-group errors; all 100 groups count, also those without signal events
    double Mg[NGROUP], Fg[NGROUP], mM = 0, mF = 0;
    for (int g = 0; g < NGROUP; ++g) {
        Signal q = tot;
        for (int j = 0; j < NBIN; ++j) {
            q.n[j] -= n.groups[g].n[j]; q.s[j] -= n.groups[g].s[j]; q.l[j] -= n.groups[g].l[j];
        }
        const Weighted u = weigh(C, q);
        mM += Mg[g] = score_M(C, W, u.selected, b, c).M;
        mF += Fg[g] = score_F(C, W, u, bl, cl, C.f);
    }
    mM /= NGROUP; mF /= NGROUP;
    double vM = 0, vF = 0;
    for (int g = 0; g < NGROUP; ++g) { vM += (Mg[g] - mM) * (Mg[g] - mM); vF += (Fg[g] - mF) * (Fg[g] - mF); }
    r.sigma_M = std::sqrt(0.99 * vM);
    r.sigma_F = std::sqrt(0.99 * vF);

    const double dM = r.M - score_M(C, W, v.selected, poisson_limit(n.b), c).M;
    const double dF = r.F - score_F(C, W, v, poisson_limit(n.b_low), cl, C.f);
    const double q = 1.6448536269514722;
    r.bound_M = r.M - std::sqrt(q * r.sigma_M * q * r.sigma_M + dM * dM);
    r.bound_F = r.F - std::sqrt(q * r.sigma_F * q * r.sigma_F + dF * dF);
    r.has_exposure = equivalent_exposure(C, r.F, r.exposure);

    const long long k = r.k1 + r.k2, m = r.n1 + r.n2;
    if (r.n1 > 0 && r.n2 > 0 && k > 0 && k < m) {
        const double p = double(k) / double(m), n1 = double(r.n1), n2 = double(r.n2);
        r.z = (double(r.k1) / n1 - double(r.k2) / n2) / std::sqrt(p * (1 - p) * (1 / n1 + 1 / n2));
    }
    return r;
}

static void add_shift(const Constants& C, Result& r, int i, const Counts& n) {
    const Weights W = split_weights(C, n.n_inc, n.n_cos);
    const Weighted v = weigh(C, n.total());
    r.shifts[i] = {score_M(C, W, v.selected, double(n.b), double(n.c)).M,
                   score_F(C, W, v, double(n.b_low), double(n.c_low), C.f), n.c};
    r.has_shifts = true;
}

// Section 10: the highest level that one run holds; 0 = none
static int held_level(const Result& r) {
    auto ge = [](double x, double L) { return x >= L - 1e-9; };
    if (!(ge(r.M, 0.15) && r.c <= 3 && std::fabs(r.z) <= 3 + 1e-9)) return 0;
    if (!ge(r.M, 0.18)) return 1;
    if (!(ge(r.M, 0.35) && ge(r.F, 0.7) && r.c <= 1)) return 2;
    bool stable = r.has_shifts;
    for (int i = 0; stable && i < 3; ++i)
        stable = ge(r.shifts[i].M, 0.95 * r.M) && ge(r.shifts[i].F, 0.90 * r.F);
    return ge(r.bound_M, 0.60) && ge(r.bound_F, 1.7) && stable ? 4 : 3;
}

// One run: at most L2. Three runs: the highest level held by at least two of them.
static int submission_level(const vector<Result>& runs) {
    if (runs.size() == 1) return std::min(2, held_level(runs[0]));
    if (runs.size() != 3) fail("one or three runs expected");
    int h[3];
    for (int i = 0; i < 3; ++i) h[i] = held_level(runs[size_t(i)]);
    std::sort(h, h + 3);
    return h[1];
}

// The run that gives the score: the single one, or the one with the middle M; equal values in the order of the runs
static size_t score_run(const vector<Result>& runs) {
    vector<size_t> o(runs.size());
    for (size_t i = 0; i < o.size(); ++i) o[i] = i;
    std::stable_sort(o.begin(), o.end(), [&](size_t a, size_t b) { return runs[a].M < runs[b].M; });
    return o[o.size() / 2];
}

// Rule 3.6. Both orders are transitive, so neighbours in the order of a decide for all pairs.
static bool same_order(const vector<double>& a, const vector<double>& b) {
    if (a.size() != b.size()) fail("order: lists of different length");
    vector<size_t> o(a.size());
    for (size_t i = 0; i < o.size(); ++i) o[i] = i;
    std::sort(o.begin(), o.end(), [&](size_t x, size_t y) { return a[x] < a[y]; });
    for (size_t i = 1; i < o.size(); ++i) {
        const size_t x = o[i - 1], y = o[i];
        if (a[x] < a[y] ? !(b[x] < b[y]) : b[x] != b[y]) return false;
    }
    return true;
}
static string level_name(int l) { return l ? "L" + std::to_string(l) : "null"; }

// ---------------------------------------------------------------- tables
struct Event { int split, kind, cosmic, group, ebin; };
using Truth = std::unordered_map<string, Event>;

static bool is_key(const string& s) {
    return s.size() == 16 && s.find_first_not_of("0123456789abcdef") == string::npos;
}

static void add_truth(Truth& t, const string& line) {
    vector<string> f;
    std::stringstream ss(line);
    for (string x; std::getline(ss, x, ',');) f.push_back(x);
    if (f.size() != 7 || !is_key(f[0])) fail("truth: bad line " + line);
    int v[6];
    for (int i = 0; i < 6; ++i) {
        if (f[i + 1].empty() || f[i + 1].size() > 3 || f[i + 1].find_first_not_of("0123456789") != string::npos) fail("truth: bad line " + line);
        v[i] = std::stoi(f[i + 1]);
    }
    if (v[0] > 2 || v[1] > 3 || v[2] > 1 || v[3] >= NGROUP || v[4] >= NBIN) fail("truth: value out of range " + line);
    if (!t.emplace(f[0], Event{v[0], v[1], v[2], v[3], v[4]}).second) fail("truth: key twice " + f[0]);
}

static bool eat_number(const string& s, size_t& p) {
    auto digits = [&] { const size_t q = p; while (p < s.size() && s[p] >= '0' && s[p] <= '9') ++p; return p > q; };
    if (p < s.size() && s[p] == '-') ++p;
    if (!digits()) return false;
    if (p < s.size() && s[p] == '.') { ++p; if (!digits()) return false; }
    if (p < s.size() && (s[p] == 'e' || s[p] == 'E')) {
        ++p;
        if (p < s.size() && (s[p] == '+' || s[p] == '-')) ++p;
        if (!digits()) return false;
    }
    return true;
}

struct Prediction { string key; double score, energy; };

static bool parse_line(const string& s, Prediction& out) {  // rule 3.2
    if (s.size() < 17 || s[16] != ',' || !is_key(s.substr(0, 16))) return false;
    size_t p = 17;
    if (!eat_number(s, p) || p >= s.size() || s[p] != ',') return false;
    const size_t q = ++p;
    if (!eat_number(s, p) || p != s.size()) return false;
    out = {s.substr(0, 16), std::strtod(s.c_str() + 17, nullptr), std::strtod(s.c_str() + q, nullptr)};
    return true;
}

struct Row { const Event* e; double score, energy; };

static vector<Row> check_predictions(const Truth& t, int split, const vector<string>& lines, const string& name) {
    vector<Prediction> ps(lines.size());
    for (size_t i = 0; i < lines.size(); ++i)
        if (!parse_line(lines[i], ps[i])) fail("rule 3.2: " + name + ", line " + std::to_string(i + 2));
    size_t n = 0;
    for (const auto& e : t) n += e.second.split == split;
    std::set<string> seen;
    vector<Row> r;
    for (const auto& p : ps) {
        const auto it = t.find(p.key);
        if (it == t.end() || it->second.split != split || !seen.insert(p.key).second) fail("rule 3.3: " + name + ", key " + p.key);
        r.push_back({&it->second, p.score, p.energy});
    }
    if (r.size() != n) fail("rule 3.3: " + name + ", events are missing");
    for (const auto& x : r)
        if (!std::isfinite(x.score) || !std::isfinite(x.energy) || !(x.energy > 0)) fail("rule 3.4: " + name);
    if (std::all_of(r.begin(), r.end(), [&](const Row& x) { return x.score == r[0].score; })) fail("rule 3.5: " + name);
    return r;
}

static vector<string> read_prediction_file(const string& path) {
    const string s = slurp(path), head = "key,score,energy\n";
    if (s.compare(0, head.size(), head) != 0 || s.back() != '\n') fail("rule 3.1: " + path);
    vector<string> out;
    for (size_t p = head.size(); p < s.size();) {
        const size_t q = s.find('\n', p);
        out.push_back(s.substr(p, q - p));
        p = q + 1;
    }
    return out;
}

static Counts count(const vector<Row>& rows, double t) {
    Counts n;
    for (const auto& r : rows) {
        const Event& e = *r.e;
        const bool sel = r.score >= t, low = sel && r.energy < 600;
        if (e.kind == 0 || e.kind == 2) ++n.n_inc;
        if (e.cosmic) { ++n.n_cos; n.c += sel; n.c_low += low; }
        if (e.kind == 0) { n.b += sel; n.b_low += low; }
        if (e.kind == 1) { Signal& g = n.groups[e.group]; ++g.n[e.ebin]; g.s[e.ebin] += sel; g.l[e.ebin] += low; }
        if (e.kind == 2) { ++n.n2; n.k2 += sel; }
    }
    return n;
}

// Section 7
static double find_threshold(const Constants& C, vector<Row> rows) {
    std::sort(rows.begin(), rows.end(), [](const Row& a, const Row& b) { return a.score > b.score; });
    const Counts all = count(rows, INFINITY);
    const Weights W = split_weights(C, all.n_inc, all.n_cos);
    Signal g = all.total();
    vector<std::pair<double, double>> cand;  // (t, M), t falling
    double best = -1;
    long long b = 0, c = 0;
    for (size_t i = 0; i < rows.size();) {
        const double t = rows[i].score;
        bool signal = false;
        for (; i < rows.size() && rows[i].score == t; ++i) {
            const Event& e = *rows[i].e;
            c += e.cosmic;
            b += e.kind == 0;
            if (e.kind == 1) { ++g.s[e.ebin]; signal = true; }
        }
        if (!signal) continue;
        cand.emplace_back(t, score_M(C, W, weigh(C, g).selected, double(b) + 1, double(c)).M);
        best = std::max(best, cand.back().second);
    }
    for (const auto& x : cand)
        if (x.second >= best * (1 - 1e-12)) return x.first;
    fail("no signal event in the validation split: no threshold");
}

struct Run { double threshold; Result r; };

static Run evaluate_run(const Constants& C, const Truth& t, const vector<string>& val, const vector<string>& test,
                        const vector<string>* shifted) {
    const auto v = check_predictions(t, 1, val, "val");
    const auto e = check_predictions(t, 2, test, "test");
    Run run;
    run.threshold = find_threshold(C, v);
    run.r = evaluate(C, count(e, run.threshold));
    if (shifted)
        for (int i = 0; i < 3; ++i)
            add_shift(C, run.r, i, count(check_predictions(t, 2, shifted[i], "S" + std::to_string(i + 1)), run.threshold));
    return run;
}

// ---------------------------------------------------------------- hash and truth (sections 2, 3)
static string event_key(const string& run, const string& subrun, const string& event) {
    return hex(sha256("mbnue-key-v1|" + run + "|" + subrun + "|" + event), 8);
}
static int split_of(const string& run) {
    const uint64_t m = first8("mbnue-split-v1|" + run) % 20;
    return m <= 8 ? 0 : m <= 11 ? 1 : 2;
}
static int group_of(const string& run, const string& subrun) {
    return int(first8("mbnue-group-v1|" + run + "|" + subrun) % 100);
}

struct TruthOut { int kind, cosmic, ebin, category; };
static TruthOut truth_of(bool inclusive, long long is_cc, long long pdg, double E, const double* v, long long deposits,
                         const vector<double>& flashes) {
    const bool inside = 3 < v[0] && v[0] < 253.35 && std::fabs(v[1]) < 113.5 && 3 < v[2] && v[2] < 1033.8;
    const long long apdg = pdg < 0 ? -pdg : pdg;
    const bool sig = is_cc == 1 && apdg == 12 && inside;
    TruthOut o{};
    o.kind = inclusive ? (sig ? 2 : 0) : (sig ? 1 : 3);
    o.ebin = int(std::min(80.0, std::floor(20 * E)));
    o.cosmic = inclusive && deposits == 0 && std::any_of(flashes.begin(), flashes.end(), [](double p) { return p > 50; });
    if (o.kind == 0) o.category = deposits == 0 ? 1 : !inside ? 2 : is_cc != 1 ? 3 : apdg == 14 ? 4 : 5;
    return o;
}

// ---------------------------------------------------------------- conformance vectors (section 11)
static string show(double v) { char b[40]; std::snprintf(b, sizeof b, "%.17g", v); return b; }

class Case {
    string where;
    bool ok = true;
public:
    Case(const string& list, size_t i) : where(list + "[" + std::to_string(i) + "]") {}
    void miss(const string& f, const string& want, const string& got) {
        ok = false;
        std::cout << where << " " << f << ": expected " << want << ", got " << got << "\n";
    }
    void exact(const string& f, const Json& want, long long got) {
        if (want.integer() != got) miss(f, want.s, std::to_string(got));
    }
    void text(const string& f, const Json& want, const string& got) {
        const string w = want.type == Json::Null ? "null" : want.text();
        if (w != got) miss(f, w, got);
    }
    void reported(const string& f, const Json& want, double got) {
        const double b = want.num();
        if (!(std::fabs(got - b) <= 1e-9 * std::max(1.0, std::fabs(b)))) miss(f, want.s, show(got));
    }
    void result(const Json& x, const Result& r) {
        exact("b", x["b"], r.b); exact("b_low", x["b_low"], r.b_low);
        exact("c", x["c"], r.c); exact("c_low", x["c_low"], r.c_low);
        exact("k1", x["k1"], r.k1); exact("n1", x["n1"], r.n1);
        exact("k2", x["k2"], r.k2); exact("n2", x["n2"], r.n2);
        reported("efficiency", x["efficiency"], r.eff); reported("purity", x["purity"], r.purity);
        reported("M", x["M"], r.M); reported("F", x["F"], r.F);
        reported("F_f0", x["F_f0"], r.F_f0); reported("F_f0.1", x["F_f0.1"], r.F_f01);
        reported("S", x["S"], r.S); reported("N", x["N"], r.N);
        reported("sigma_M", x["sigma_M"], r.sigma_M); reported("sigma_F", x["sigma_F"], r.sigma_F);
        reported("bound_M", x["bound_M"], r.bound_M); reported("bound_F", x["bound_F"], r.bound_F);
        const Json& E = x["exposure"];
        if ((E.type != Json::Null) != r.has_exposure) miss("exposure", E.type == Json::Null ? "null" : E.s, r.has_exposure ? show(r.exposure) : "null");
        else if (r.has_exposure) reported("exposure", E, r.exposure);
        reported("z", x["z"], r.z);
        const Json& s = x["shifts"];
        if ((s.type != Json::Null) != r.has_shifts) { miss("shifts", s.type == Json::Null ? "null" : "values", r.has_shifts ? "values" : "null"); return; }
        for (int i = 0; r.has_shifts && i < 3; ++i) {
            const string n = "S" + std::to_string(i + 1);
            reported(n + ".M", s[n]["M"], r.shifts[i].M);
            reported(n + ".F", s[n]["F"], r.shifts[i].F);
            exact(n + ".c", s[n]["c"], r.shifts[i].c);
        }
    }
    void levels(const Json& v, const Result& r) {
        text("level_as_one_run", v["level_as_one_run"], level_name(submission_level({r})));
        text("level_as_three_runs", v["level_as_three_runs"], level_name(submission_level({r, r, r})));
    }
    bool passed() const { return ok; }
};

static vector<string> text_list(const Json& j) {
    if (j.type != Json::Arr) fail("JSON: list expected");
    vector<string> r;
    for (const auto& x : j.a) r.push_back(x.text());
    return r;
}

static void check_hash(const Constants&, const Json& v, Case& k) {
    const string run = std::to_string(v["run"].integer()), sub = std::to_string(v["subrun"].integer()), ev = std::to_string(v["event"].integer());
    k.text("key", v["key"], event_key(run, sub, ev));
    k.exact("split", v["split"], split_of(run));
    k.exact("group", v["group"], group_of(run, sub));
}

static void check_truth(const Constants&, const Json& v, Case& k) {
    double x[3];
    for (size_t i = 0; i < 3; ++i) x[i] = v["nu_vtx"][i].num();
    vector<double> fl;
    for (const auto& f : v["flashes"].a) fl.push_back(f.num());
    const string& s = v["sample"].text();
    if (s != "inclusive" && s != "nue") fail("unknown sample " + s);
    const TruthOut o = truth_of(s == "inclusive", v["is_cc"].integer(), v["nu_pdg"].integer(), v["nu_energy"].num(), x, v["n_deposits"].integer(), fl);
    k.exact("kind", v["kind"], o.kind); k.exact("cosmic", v["cosmic"], o.cosmic);
    k.exact("ebin", v["ebin"], o.ebin); k.exact("category", v["category"], o.category);
}

static void check_score(const Constants& C0, const Json& v, Case& k) {
    Constants C = C0;
    C.W_full = v["W_full"].num(); C.X = v["X"].num();
    Truth t;
    for (const auto& l : v["truth"].a) add_truth(t, l.text());
    vector<string> sh[3];
    const bool shifted = v["S1"].type != Json::Null;
    if (shifted) for (int i = 0; i < 3; ++i) sh[i] = text_list(v["S" + std::to_string(i + 1)]);
    const Run run = evaluate_run(C, t, text_list(v["val"]), text_list(v["test"]), shifted ? sh : nullptr);
    k.reported("threshold", v["expect"]["threshold"], run.threshold);
    k.result(v["expect"], run.r);
    k.levels(v, run.r);
}

static void check_counts(const Constants& C, const Json& v, Case& k) {
    auto common = [&](const Json& src, Counts& n) {
        n.b = src["b"].integer(); n.b_low = src["b_low"].integer(); n.c = src["c"].integer(); n.c_low = src["c_low"].integer();
        n.n_inc = v["n_inc"].integer(); n.n_cos = v["n_cos"].integer();
    };
    const Json& rows = v["rows"];
    Counts n;
    common(v, n);
    n.k2 = v["k2"].integer(); n.n2 = v["n2"].integer();
    auto fill = [&](Counts& to, const Json* sh) {
        for (size_t i = 0; i < rows.a.size(); ++i) {
            const long long g = rows[i][0].integer(), j = rows[i][1].integer();
            if (g < 0 || g >= NGROUP || j < 0 || j >= NBIN) fail("counts: bad row");
            Signal& q = to.groups[size_t(g)];
            q.n[j] += rows[i][2].integer();
            q.s[j] += sh ? (*sh)[i][0].integer() : rows[i][3].integer();
            q.l[j] += sh ? (*sh)[i][1].integer() : rows[i][4].integer();
        }
    };
    fill(n, nullptr);
    Result r = evaluate(C, n);
    if (v["shifts"].type != Json::Null)
        for (int i = 0; i < 3; ++i) {
            const Json& s = v["shifts"]["S" + std::to_string(i + 1)];
            Counts m;
            common(s, m);
            fill(m, &s["rows"]);
            add_shift(C, r, i, m);
        }
    k.result(v["expect"], r);
    k.levels(v, r);
}

static void check_levels(const Constants&, const Json& v, Case& k) {
    vector<Result> runs;
    for (const auto& x : v["runs"].a) {
        Result r{};
        r.M = x["M"].num(); r.F = x["F"].num(); r.bound_M = x["bound_M"].num(); r.bound_F = x["bound_F"].num();
        r.c = x["c"].integer(); r.z = x["z"].num();
        const Json& s = x["shifts"];
        r.has_shifts = s.type != Json::Null;
        for (int i = 0; r.has_shifts && i < 3; ++i) {
            const Json& y = s["S" + std::to_string(i + 1)];
            r.shifts[i] = {y["M"].num(), y["F"].num(), y["c"].integer()};
        }
        runs.push_back(r);
    }
    k.text("level", v["expect"]["level"], level_name(submission_level(runs)));
    k.reported("score", v["expect"]["score"], runs[score_run(runs)].M);
}

static void check_order(const Constants&, const Json& v, Case& k) {
    vector<double> a, b;
    for (const auto& x : v["a"].a) a.push_back(x.num());
    for (const auto& x : v["b"].a) b.push_back(x.num());
    const Json& want = v["same"];
    if (want.type != Json::Bool) fail("JSON: yes/no expected");
    const bool same = same_order(a, b);
    if (same != want.b) k.miss("same", want.b ? "true" : "false", same ? "true" : "false");
}

static void check_line(const Constants&, const Json& v, Case& k) {
    Prediction p;
    const bool ok = parse_line(v["text"].text(), p);
    if (ok != v["ok"].b) k.miss("ok", v["ok"].b ? "true" : "false", ok ? "true" : "false");
}

static int run_vectors(const Constants& C, const string& path) {
    const Json v = JsonReader(slurp(path)).read();
    const std::pair<const char*, void (*)(const Constants&, const Json&, Case&)> lists[] = {
        {"hash", check_hash}, {"truth", check_truth}, {"score", check_score}, {"counts", check_counts},
        {"levels", check_levels}, {"order", check_order}, {"line", check_line}};
    size_t n = 0, good = 0;
    for (const auto& l : lists) {
        const Json& list = v[l.first];
        if (list.type != Json::Arr || list.a.empty()) fail(string("empty list ") + l.first);
        for (size_t i = 0; i < list.a.size(); ++i, ++n) {
            Case k(l.first, i);
            try {
                l.second(C, list[i], k);
            } catch (const std::exception& e) {
                k.miss("case", "values", string("error: ") + e.what());
            }
            good += k.passed();
        }
    }
    std::cout << good << " of " << n << " cases passed\n";
    return good == n ? 0 : 1;
}

// ---------------------------------------------------------------- one run directory
static int run_directory(Constants C, int argc, char** argv) {
    const string text = slurp(argv[3]), dir = string(argv[4]) + "/";
    auto number = [](const char* s) {
        size_t p = 0;
        const string t = s;
        if (!eat_number(t, p) || p != t.size()) fail("bad number " + t);
        return std::strtod(s, nullptr);
    };
    if (argc > 5) C.W_full = number(argv[5]);
    if (argc > 6) C.X = number(argv[6]);
    // With the real constants only the published truth table is allowed (section 3).
    if (argc == 5 && hex(sha256(text), 32) != "64a0409019b57a903695b81e8e40d81d7506d0adc3cb2860feadaf261ab23b33")
        fail("the truth table is not the published one (give W_full and X to use another table)");
    Truth t;
    std::istringstream in(text);
    string line;
    if (!std::getline(in, line) || line != "key,split,kind,cosmic,group,ebin,category") fail("truth: wrong first line");
    while (std::getline(in, line)) add_truth(t, line);

    int present = 0;
    string names[3];
    for (int i = 0; i < 3; ++i) {
        names[i] = dir + "test_S" + std::to_string(i + 1) + ".csv";
        present += bool(std::ifstream(names[i]));
    }
    if (present != 0 && present != 3) fail("rule 2.2: some of test_S1.csv, test_S2.csv, test_S3.csv are missing");
    // Rules 3.1 to 3.5 file by file, so that the first broken rule is the one reported.
    auto load = [&](const string& path, int split) {
        vector<string> lines = read_prediction_file(path);
        check_predictions(t, split, lines, path);
        return lines;
    };
    const auto val = load(dir + "val.csv", 1);
    const auto test = load(dir + "test.csv", 2);
    vector<string> sh[3];
    if (present) for (int i = 0; i < 3; ++i) sh[i] = load(names[i], 2);
    const Run run = evaluate_run(C, t, val, test, present ? sh : nullptr);
    const Result& r = run.r;
    auto real = [](const string& n, double v) { std::cout << n << " " << show(v) << "\n"; };
    auto whole = [](const string& n, long long v) { std::cout << n << " " << v << "\n"; };
    real("threshold", run.threshold);
    whole("b", r.b); whole("b_low", r.b_low); whole("c", r.c); whole("c_low", r.c_low);
    whole("k1", r.k1); whole("n1", r.n1); whole("k2", r.k2); whole("n2", r.n2);
    real("efficiency", r.eff); real("purity", r.purity); real("M", r.M); real("F", r.F);
    real("F_f0", r.F_f0); real("F_f0.1", r.F_f01); real("S", r.S); real("N", r.N);
    real("sigma_M", r.sigma_M); real("sigma_F", r.sigma_F); real("bound_M", r.bound_M); real("bound_F", r.bound_F);
    if (r.has_exposure) real("E", r.exposure); else std::cout << "E null\n";
    real("z", r.z);
    for (int i = 0; r.has_shifts && i < 3; ++i) {
        const string n = "S" + std::to_string(i + 1);
        real(n + ".M", r.shifts[i].M); real(n + ".F", r.shifts[i].F); whole(n + ".c", r.shifts[i].c);
    }
    std::cout << "level_as_one_run " << level_name(submission_level({r})) << "\n";
    std::cout << "level_as_three_runs " << level_name(submission_level({r, r, r})) << "\n";
    return 0;
}

int main(int argc, char** argv) {
    try {
        if (argc == 3) return run_vectors(read_constants(JsonReader(slurp(argv[1])).read()), argv[2]);
        if (argc >= 5 && argc <= 7 && string(argv[2]) == "score")
            return run_directory(read_constants(JsonReader(slurp(argv[1])).read()), argc, argv);
        std::cerr << "usage: score2 constants.json vectors.json\n"
                     "       score2 constants.json score truth.csv RUN_DIR [W_full [X]]\n";
    } catch (const std::exception& e) {
        std::cerr << "score2: " << e.what() << "\n";
    }
    return 2;
}
