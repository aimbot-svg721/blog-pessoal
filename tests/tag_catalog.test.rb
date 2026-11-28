# frozen_string_literal: true

require 'minitest/autorun'
require 'open3'
require 'tmpdir'

ROOT = File.expand_path('..', __dir__)

class TagCatalogTest < Minitest::Test
  def test_catalog_check_passes_for_current_published_posts
    _out, err, status = Open3.capture3('ruby', 'scripts/tag_catalog.rb', '--check', chdir: ROOT)
    assert status.success?, err
  end

  def test_catalog_search_finds_imo
    out, _err, status = Open3.capture3('ruby', 'scripts/tag_catalog.rb', '--search', 'olimpiada internacional', chdir: ROOT)
    assert status.success?
    assert_includes out, 'IMO -> IMO'
  end
end
